# comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers runtime API

- Module: comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:00Z
- Symbols: 266
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "CustomizationTabs", 
    "CustomizationType", 
    "EditableStyleMode", 
    "GUI_ITEM_TYPE", 
    "IComp7Controller", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_currentVehicle", 
    "getComp7Criteria", 
    "getComp7DossierStats", 
    "getComp7ProgressionStyle", 
    "getComp7ProgressionStyleCamouflage", 
    "getMaxLevelAndBattlesVehicleSortKey", 
    "getPreviewOutfit", 
    "getStylePreviewVehicle", 
    "getVehicleForStyle", 
    "hasVehicleForCustomization", 
    "isC11nItemTokenAttainable", 
    "logging", 
    "qualificationQuestIDBySeasonNumber", 
    "selectStyleAndDecalInC11nHangar", 
    "serializeToken", 
    "shuffle", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.CustomizationTabs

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.CustomizationType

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_EditableStyleMode__getSuitableIntCD", 
    "_EditableStyleMode__installItemToAllAreas", 
    "_EditableStyleMode__processDependentTypes", 
    "_EditableStyleMode__saveDiffs", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_installItem", 
    "_iterOutfitsWithoutItem", 
    "_onStart", 
    "_onStop", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_settingsCore", 
    "_validateItem", 
    "baseOutfits", 
    "changeCamouflageColor", 
    "changeCamouflageScale", 
    "clearStyle", 
    "getAnchorParams", 
    "getComponentFromSlot", 
    "getDependenciesData", 
    "getItemFromSlot", 
    "getItemInventoryCount", 
    "getPurchaseItems", 
    "getSlotDataFromBaseOutfit", 
    "getSlotDataFromSlot", 
    "getStyleProgressionLevel", 
    "installItemToAllSeasons", 
    "isBaseItem", 
    "isPossibleToInstallItemForAllSeasons", 
    "style"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__getSuitableIntCD

- Kind: method
- Signature: (self, unsuitableItem, dependentByType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__installItemToAllAreas

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__processDependentTypes

- Kind: method
- Signature: (self, selItemTypeID, selItemID, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__saveDiffs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._fillOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._getAnchorVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._iterOutfitsWithoutItem

- Kind: method
- Signature: (self, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._selectSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._validateItem

- Kind: method
- Signature: (self, item, slotId, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.baseOutfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.changeCamouflageColor

- Kind: method
- Signature: (self, slotId, paletteIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.changeCamouflageScale

- Kind: method
- Signature: (self, slotId, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.clearStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getAnchorParams

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getComponentFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getDependenciesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getItemFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getItemInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getPurchaseItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getSlotDataFromBaseOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getSlotDataFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getStyleProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.installItemToAllSeasons

- Kind: method
- Signature: (self, slotId, slotData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.isBaseItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.isPossibleToInstallItemForAllSeasons

- Kind: method
- Signature: (self, slotId, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.GUI_ITEM_TYPE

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers._logger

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.g_currentVehicle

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getComp7Criteria

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getComp7DossierStats

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getComp7ProgressionStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getComp7ProgressionStyleCamouflage

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getMaxLevelAndBattlesVehicleSortKey

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getPreviewOutfit

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getStylePreviewVehicle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.getVehicleForStyle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.hasVehicleForCustomization

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.isC11nItemTokenAttainable

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.qualificationQuestIDBySeasonNumber

- Kind: function
- Signature: (seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.selectStyleAndDecalInC11nHangar

- Kind: function
- Signature: (c11n, items, styleCD, decalCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.serializeToken

- Kind: function
- Signature: (styleId, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.shuffle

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

- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__getSuitableIntCD (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__installItemToAllAreas (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__processDependentTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._EditableStyleMode__saveDiffs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._applyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._cancelChanges (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._fillOutfits (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._getAnchorVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._installItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._iterOutfitsWithoutItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onStart (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onStop (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._onVehicleChangeStarted (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._removeItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._selectItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._selectSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode._validateItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.changeCamouflageColor (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.changeCamouflageScale (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.clearStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getComponentFromSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getDependenciesData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getItemFromSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getItemInventoryCount (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getPurchaseItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getSlotDataFromBaseOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getSlotDataFromSlot (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.getStyleProgressionLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.installItemToAllSeasons (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.isBaseItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.isPossibleToInstallItemForAllSeasons (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.baseOutfits (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode.style (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.EditableStyleMode — INHERITS → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createBadge (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createShell (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createTankman (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_c11n_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:00Z | runtime_introspection | Read-only REPL inventory: 266 symbols and 254 relationships.
