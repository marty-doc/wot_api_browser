# gui.impl.lobby.hangar.base.account_styles runtime API

- Module: gui.impl.lobby.hangar.base.account_styles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:07Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.base.account_styles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountStyles", 
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IAccountStyles", 
    "ICustomizationService", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "UPDATES", 
    "absolute_import", 
    "dependency", 
    "take3DStyles", 
    "typing"
  ]
}

### gui.impl.lobby.hangar.base.account_styles.AccountStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

### gui.impl.lobby.hangar.base.account_styles.AccountStyles._AccountStyles__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.AccountStyles._AccountStyles__updateCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.recalculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.AccountStyles.vehiclesWith3DStyles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.AccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.account_styles.GUI_ITEM_TYPE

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

### gui.impl.lobby.hangar.base.account_styles.IAccountStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.account_styles.IAccountStyles.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IAccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.IAccountStyles.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IAccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.IAccountStyles.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IAccountStyles"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService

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

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.ICustomizationService"
}

### gui.impl.lobby.hangar.base.account_styles.IItemsCache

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

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

### gui.impl.lobby.hangar.base.account_styles.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.IItemsCache"
}

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

### gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA"
}

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.RequestCriteria"
}

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.RequestCriteria"
}

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.RequestCriteria"
}

### gui.impl.lobby.hangar.base.account_styles.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.account_styles.RequestCriteria"
}

### gui.impl.lobby.hangar.base.account_styles.take3DStyles

- Kind: function
- Signature: (customizationSerivce)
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

- gui.impl.lobby.hangar.base.account_styles.AccountStyles — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.AccountStyles.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.AccountStyles.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.AccountStyles.recalculate (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.account_styles.AccountStyles.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.account_styles.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.AccountStyles — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.IAccountStyles — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.IAccountStyles.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IAccountStyles — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.IAccountStyles.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IAccountStyles — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.account_styles.IAccountStyles.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.IAccountStyles — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.account_styles.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.account_styles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.account_styles.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.account_styles.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.hangar.base.account_styles.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.account_styles.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.hangar.base.account_styles.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.account_styles — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.account_styles — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.account_styles — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:07Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 88 relationships.
