# gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:57Z
- Symbols: 224
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "Anchor", 
    "Area", 
    "C11nId", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "DisjointSet", 
    "EDITABLE_STYLE_APPLY_TO_ALL_AREAS_TYPES", 
    "GUI", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IHangarSpace", 
    "ISettingsCore", 
    "Math", 
    "SLOT_ASPECT_RATIO", 
    "Vector3", 
    "VehicleAnchorsUpdater", 
    "_LINES_SHIFT", 
    "_MIN_PROJECTION_DECAL_ANCHORS_DIST", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "defaultdict", 
    "dependency", 
    "division", 
    "g_currentVehicle", 
    "getAnchorShiftParams", 
    "getProjectionSlotFormfactor", 
    "isItemsQuantityLimitReached", 
    "isSlotFilled", 
    "logging", 
    "math", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_Anchor__anchorShift", 
    "_Anchor__ctx", 
    "_Anchor__direction", 
    "_Anchor__position", 
    "_Anchor__service", 
    "_Anchor__slotId", 
    "_Anchor__uid", 
    "changeState", 
    "destroy", 
    "direction", 
    "position", 
    "setShift", 
    "setup", 
    "shift", 
    "slotId", 
    "state", 
    "stateID", 
    "uid", 
    "updateState", 
    "updater"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.changeState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.setShift

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.shift

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.stateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.uid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.updater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Area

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.CustomizationModes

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.CustomizationTabs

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "add", 
    "clear", 
    "fromIterables", 
    "getRoot", 
    "getSubset", 
    "inSameSubset", 
    "nsubsets", 
    "subsets", 
    "union"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.add

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.fromIterables

- Kind: method
- Signature: (cls, iterables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.getRoot

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.getSubset

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.inSameSubset

- Kind: method
- Signature: (self, elementA, elementB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.nsubsets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.subsets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.union

- Kind: method
- Signature: (self, elementA, elementB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_VehicleAnchorsUpdater__changeAnchorsStates", 
    "_VehicleAnchorsUpdater__delAllAnchors", 
    "_VehicleAnchorsUpdater__hangarSpace", 
    "_VehicleAnchorsUpdater__onAnchorHovered", 
    "_VehicleAnchorsUpdater__onAnchorUnhovered", 
    "_VehicleAnchorsUpdater__onCarouselItemSelected", 
    "_VehicleAnchorsUpdater__onCarouselItemUnselected", 
    "_VehicleAnchorsUpdater__onChangesCanceled", 
    "_VehicleAnchorsUpdater__onInterfaceScaleChanged", 
    "_VehicleAnchorsUpdater__onItemInstalled", 
    "_VehicleAnchorsUpdater__onItemsRemoved", 
    "_VehicleAnchorsUpdater__onPropertySheetHidden", 
    "_VehicleAnchorsUpdater__onPropertySheetShown", 
    "_VehicleAnchorsUpdater__onSeasonChanged", 
    "_VehicleAnchorsUpdater__onVehicleChangeStarted", 
    "_VehicleAnchorsUpdater__onVehicleChanged", 
    "_VehicleAnchorsUpdater__onVehicleLoadFinished", 
    "_VehicleAnchorsUpdater__onVehicleLoadStarted", 
    "_VehicleAnchorsUpdater__resetCollisions", 
    "_VehicleAnchorsUpdater__service", 
    "_VehicleAnchorsUpdater__setCollisions", 
    "_VehicleAnchorsUpdater__settingsCore", 
    "_VehicleAnchorsUpdater__spreadAnchorsApart", 
    "_VehicleAnchorsUpdater__subscribeToAppearanceChange", 
    "_VehicleAnchorsUpdater__unsubscribeFromAppearanceChange", 
    "_VehicleAnchorsUpdater__updateAnchorsState", 
    "_VehicleAnchorsUpdater__updateAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateAttachmentAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateDecalAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateProjectionDecalAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateRegionsAnchorsVisability", 
    "attachMenuToAnchor", 
    "changeAnchorParams", 
    "displayLine", 
    "displayMenu", 
    "getAnchorState", 
    "getProcessedAnchor", 
    "hideAllAnchors", 
    "onAnchorStateChanged", 
    "onCameraLocated", 
    "registerInscriptionController", 
    "setAnchorShift", 
    "setAnchors", 
    "setMainView", 
    "setMenuParams", 
    "startUpdater", 
    "stopUpdater", 
    "updateAnchorPositionAndNormal"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__changeAnchorsStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__delAllAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorHovered

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorUnhovered

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemSelected

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemUnselected

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onChangesCanceled

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onInterfaceScaleChanged

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemInstalled

- Kind: method
- Signature: (self, item, slotId, season, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemsRemoved

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetShown

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onSeasonChanged

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__resetCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__setCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__spreadAnchorsApart

- Kind: method
- Signature: (self, visibleAnchors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__subscribeToAppearanceChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__unsubscribeFromAppearanceChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAttachmentAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateDecalAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateProjectionDecalAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateRegionsAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.attachMenuToAnchor

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.changeAnchorParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.displayLine

- Kind: method
- Signature: (self, display)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.displayMenu

- Kind: method
- Signature: (self, display)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.getAnchorState

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.getProcessedAnchor

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.hideAllAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.onAnchorStateChanged

- Kind: method
- Signature: (self, uid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.onCameraLocated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.registerInscriptionController

- Kind: method
- Signature: (self, inscriptionController, inputLines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.setAnchorShift

- Kind: method
- Signature: (self, slotId, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.setAnchors

- Kind: method
- Signature: (self, displayObjects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.setMainView

- Kind: method
- Signature: (self, displayObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.setMenuParams

- Kind: method
- Signature: (self, menuDisplayObject, menuWidth, menuHeight, menuCenterX, menuCenterY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.startUpdater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.stopUpdater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.updateAnchorPositionAndNormal

- Kind: method
- Signature: (self, slotId, position, normal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater._LINES_SHIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater._MIN_PROJECTION_DECAL_ANCHORS_DIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater._logger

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.defaultdict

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.getAnchorShiftParams

- Kind: function
- Signature: (positionA, positionB, normal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.getProjectionSlotFormfactor

- Kind: function
- Signature: (slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.isItemsQuantityLimitReached

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.isSlotFilled

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.viewvalues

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

- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.setShift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.direction (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.position (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.shift (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.stateID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.uid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor.updater (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Anchor — INHERITS → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchor_states.StateContext (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.C11nId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.fromIterables (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.getRoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.getSubset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.inSameSubset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.union (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.nsubsets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet.subsets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.DisjointSet — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.angle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.cross2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.distSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.distTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.dot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.flatDistSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.flatDistTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.getVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.isZero (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.list (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.normalise (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.scale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.setPitchYaw (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.setVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.signedAngle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.tuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.isReference (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.length (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.lengthSquared (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.pitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.x (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.y (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.yaw (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3.z (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__changeAnchorsStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__delAllAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorUnhovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onChangesCanceled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onInterfaceScaleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemsRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onSeasonChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__resetCollisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__setCollisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__spreadAnchorsApart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__subscribeToAppearanceChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__unsubscribeFromAppearanceChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAttachmentAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateDecalAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateProjectionDecalAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateRegionsAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.attachMenuToAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.changeAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.displayLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.displayMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.getAnchorState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.getProcessedAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.hideAllAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.onAnchorStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.onCameraLocated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.registerInscriptionController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.setAnchorShift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.setAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.setMainView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.setMenuParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.startUpdater (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.stopUpdater (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater.updateAnchorPositionAndNormal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.VehicleAnchorsUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater — IMPORTS → GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater — IMPORTS → Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater — IMPORTS → math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.vehicle_anchors_updater — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:57Z | runtime_introspection | Read-only REPL inventory: 224 symbols and 220 relationships.
