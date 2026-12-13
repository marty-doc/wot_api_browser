# gui.impl.lobby.clan_supply.pages.progression_page runtime API

- Module: gui.impl.lobby.clan_supply.pages.progression_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:22Z
- Symbols: 163
- Resources: 0

## Runtime symbols

### gui.impl.lobby.clan_supply.pages.progression_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BONUSES_ORDER", 
    "Currency", 
    "DEFAULT_STAGE_ID", 
    "DataNames", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "IWebController", 
    "PointStatus", 
    "ProgressionPage", 
    "ProgressionScreenStatus", 
    "PurchaseProgressionStageCtx", 
    "StageInfoStatus", 
    "StageModel", 
    "StageScreenStatus", 
    "StageStatus", 
    "SubModelPresenter", 
    "_logger", 
    "adisp_process", 
    "composeBonuses", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "fillVehicleModel", 
    "findFirst", 
    "findVehicle", 
    "g_clanCache", 
    "getClanSupplyBonusPacker", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "showVehicleHubOverview", 
    "typing"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.Currency"
}

### gui.impl.lobby.clan_supply.pages.progression_page.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.Currency"
}

### gui.impl.lobby.clan_supply.pages.progression_page.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.Currency"
}

### gui.impl.lobby.clan_supply.pages.progression_page.DEFAULT_STAGE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.clan_supply.pages.progression_page.DataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.GUI_ITEM_TYPE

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

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService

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

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache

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

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.IWebController"
}

### gui.impl.lobby.clan_supply.pages.progression_page.PointStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "PURCHASED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_ProgressionPage__c11nService", 
    "_ProgressionPage__cachedProgressData", 
    "_ProgressionPage__cachedSettingsData", 
    "_ProgressionPage__checkProgressionIsCompleted", 
    "_ProgressionPage__fillStageModel", 
    "_ProgressionPage__fillVehicleModel", 
    "_ProgressionPage__findInitialSelectedStage", 
    "_ProgressionPage__findStyleRewardID", 
    "_ProgressionPage__findVehicleRewardIntCD", 
    "_ProgressionPage__isFindSelectedStageNeeded", 
    "_ProgressionPage__isMainRewardAvailable", 
    "_ProgressionPage__itemsCache", 
    "_ProgressionPage__onBuyStage", 
    "_ProgressionPage__onDataFailed", 
    "_ProgressionPage__onDataReceived", 
    "_ProgressionPage__onPreviewClick", 
    "_ProgressionPage__onRefresh", 
    "_ProgressionPage__onSelectStage", 
    "_ProgressionPage__onStageInfoRefresh", 
    "_ProgressionPage__rewardStyleID", 
    "_ProgressionPage__rewardVehicleIntCD", 
    "_ProgressionPage__selectedStageID", 
    "_ProgressionPage__tooltips", 
    "_ProgressionPage__updateBalance", 
    "_ProgressionPage__updateProgression", 
    "_ProgressionPage__updateStageInfo", 
    "_ProgressionPage__updateState", 
    "_ProgressionPage__validateRewards", 
    "_ProgressionPage__webController", 
    "_getCallbacks", 
    "_getEvents", 
    "createToolTip", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__checkProgressionIsCompleted

- Kind: method
- Signature: (progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__fillStageModel

- Kind: method
- Signature: (stageID, stageSettings, stageProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__fillVehicleModel

- Kind: method
- Signature: (vehicleModel, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findInitialSelectedStage

- Kind: method
- Signature: (progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findStyleRewardID

- Kind: method
- Signature: (pointSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findVehicleRewardIntCD

- Kind: method
- Signature: (pointSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__isMainRewardAvailable

- Kind: method
- Signature: (settingsData, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onBuyStage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onDataFailed

- Kind: method
- Signature: (self, dataName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onDataReceived

- Kind: method
- Signature: (self, dataName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onPreviewClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onSelectStage

- Kind: method
- Signature: (self, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onStageInfoRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateBalance

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateProgression

- Kind: method
- Signature: (self, settingsData, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateStageInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__validateRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage"
}

### gui.impl.lobby.clan_supply.pages.progression_page.ProgressionScreenStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ERROR", 
    "LOADED", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestArgs", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.getRequestArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx"
}

### gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx"
}

### gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx"
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageInfoStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AVAILABLE", 
    "PURCHASED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getIsPremium", 
    "getStatus", 
    "setId", 
    "setIsPremium", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.StageModel"
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageScreenStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ERROR", 
    "LOADED", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.StageStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "OPENED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.pages.progression_page._logger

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

### gui.impl.lobby.clan_supply.pages.progression_page.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.progression_page.composeBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.progression_page.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.progression_page.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.progression_page.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.progression_page.findVehicle

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.progression_page.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### gui.impl.lobby.clan_supply.pages.progression_page.getClanSupplyBonusPacker

- Kind: function
- Signature: (isProgression=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.progression_page.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.progression_page.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.pages.progression_page.showVehicleHubOverview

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

- gui.impl.lobby.clan_supply.pages.progression_page.Currency — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.Currency — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.Currency — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.DataNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.progression_page.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.PointStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__checkProgressionIsCompleted (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__fillStageModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__fillVehicleModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findInitialSelectedStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findStyleRewardID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__findVehicleRewardIntCD (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__isMainRewardAvailable (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onBuyStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onDataReceived (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onPreviewClick (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onSelectStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__onStageInfoRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateBalance (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateProgression (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateStageInfo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__updateState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._ProgressionPage__validateRewards (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionPage — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.ProgressionScreenStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.getRequestArgs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.getRequestType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.PurchaseProgressionStageCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.StageInfoStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.StageModel._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.StageModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.StageModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.StageModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.StageScreenStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.StageStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.clan_supply.pages.progression_page.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.clan_supply.pages.progression_page — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.pages.progression_page — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.pages.progression_page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.progression_page — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.pages.progression_page — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:55Z | runtime_introspection | Read-only REPL inventory: 163 symbols and 154 relationships.
- 2026-12-13T12:23:22Z | runtime_introspection | Read-only REPL inventory: 163 symbols and 154 relationships.
