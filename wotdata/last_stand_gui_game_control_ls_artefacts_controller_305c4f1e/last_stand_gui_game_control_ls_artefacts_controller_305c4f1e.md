# last_stand.gui.game_control.ls_artefacts_controller runtime API

- Module: last_stand.gui.game_control.ls_artefacts_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:01Z
- Symbols: 334
- Resources: 0

## Runtime symbols

### last_stand.gui.game_control.ls_artefacts_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "ARTEFACT_ID_MASK", 
    "Artefact", 
    "ArtefactPrice", 
    "ArtefactType", 
    "ArtefactsSettings", 
    "BONUS_ORDER", 
    "BoostersSettings", 
    "Currency", 
    "CustomizationsBonus", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGlobalListener", 
    "ILSArtefactsController", 
    "ILSController", 
    "ILSQuestsUICache", 
    "IntelligenceBlueprintBonus", 
    "ItemsBonus", 
    "LSArtefactsController", 
    "LootBoxTokensBonus", 
    "NationalBlueprintBonus", 
    "OpenArtefactProcessor", 
    "PHASE_COMPLETION_QUEST_BR_CONDITION", 
    "PREMIUM_ENTITLEMENTS", 
    "ProgressPointsSettings", 
    "QUEST_BONUS_CONDITIONS", 
    "QuestConditions", 
    "Rarity", 
    "SystemMessages", 
    "TOTAL_PHASE_COUNT", 
    "_VALUE_GETTER_MAP", 
    "_blueprints_national_order", 
    "absolute_import", 
    "adisp_async", 
    "backport", 
    "cmp", 
    "compareBonusesByPriority", 
    "decorators", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "getArtefactsIndex", 
    "getBlueprintsValue", 
    "getBonusPriority", 
    "getFragmentNationID", 
    "getNonQuestBonuses", 
    "getTokenValue", 
    "isArtefactQuest", 
    "itertools", 
    "mergeBonuses", 
    "namedtuple", 
    "nation", 
    "nations", 
    "typing", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.ARTEFACT_ID_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.game_control.ls_artefacts_controller.Artefact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtx"
  ], 
  "bases": [
    "last_stand.gui.game_control.ls_artefacts_controller.Artefact"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.Artefact.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.Artefact"
}

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ArtefactPrice(currency, amount)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "currency"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ArtefactPrice object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ArtefactPrice object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice.amount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice.currency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice"
}

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FINAL", 
    "KING_REWARD", 
    "SOUND", 
    "TEXT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.ArtefactsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ARTEFACT", 
    "QUEST_PREFIX", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.BoostersSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.Currency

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

### last_stand.gui.game_control.ls_artefacts_controller.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.Currency"
}

### last_stand.gui.game_control.ls_artefacts_controller.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.Currency"
}

### last_stand.gui.game_control.ls_artefacts_controller.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.Currency"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CustomizationsBonus__getCommonAwardsVOs", 
    "_CustomizationsBonus__getItemTypeStr", 
    "_CustomizationsBonus__itemTooltip", 
    "_getWrappedBonusList", 
    "c11n", 
    "compensation", 
    "getC11nItem", 
    "getCustomizations", 
    "getList", 
    "getWrappedBonus", 
    "hasAnyCustomCompensations", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.compensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getC11nItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getCustomizations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getWrappedBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.hasAnyCustomCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.GUI_ITEM_TYPE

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

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService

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

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache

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

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IEventsCache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.artefactsSorted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.geArtefactIDFromOpenToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactProgressPointsCost

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getAvailableArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getCurrentArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getFinalArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getIndex

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getKingRewardArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLastUnopenedArtefactId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getMainGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getMaxArtefactsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getProgressPointsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getRareAttachmentsFromArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactHasLootBoxGift

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactReceived

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isFinalArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isKingRewardArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.openArtefact

- Kind: method
- Signature: (self, artefactID, isSkipQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.regularArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.remainNotOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.resetSelectedArtefactID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.selectedArtefactID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSController"
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.makeItemTooltip

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "_LSArtefactsController__getFirstQuestProgress", 
    "_LSArtefactsController__handleTokensUpdate", 
    "_LSArtefactsController__onQuestsUpdated", 
    "_LSArtefactsController__updateSettings", 
    "_formatter", 
    "_getArtefactBonuses", 
    "_getArtefactLimit", 
    "_getArtefactPrice", 
    "_getArtefactQuestConditions", 
    "_getArtefactQuestSkipPrice", 
    "_getArtefactTypes", 
    "_getArtefacts", 
    "_getConfig", 
    "_initArtefacts", 
    "artefactsSorted", 
    "c11n", 
    "eventsCache", 
    "fini", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCountArtefactReceived", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "init", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "lsCtrl", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "openArtefact", 
    "questsCache", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__getFirstQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__handleTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__onQuestsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__updateSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._formatter

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactBonuses

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactLimit

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactPrice

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactQuestConditions

- Kind: method
- Signature: (self, artefactID, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactQuestSkipPrice

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactTypes

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._initArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.artefactsSorted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.geArtefactIDFromOpenToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactProgressPointsCost

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getAvailableArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getCountArtefactReceived

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getCurrentArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getFinalArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getIndex

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getKingRewardArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLackOfPointsForArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLackOfPointsForArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLastUnopenedArtefactId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getMainGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getMaxArtefactsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getProgressPointsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getRareAttachmentsFromArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isAnyArtefactsHasLootBoxGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactHasLootBoxGift

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactReceived

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isFinalArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isKingRewardArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.openArtefact

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.regularArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.remainNotOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.resetSelectedArtefactID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.selectedArtefactID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController"
}

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.lootBoxID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.tokenID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_NationalBlueprintBonus__getNationID", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "_localizedNationName", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory", 
    "getLabel", 
    "getLightViewModelData"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._localizedNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus"
}

### last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MSG_KEY", 
    "MSG_TYPE", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor"
}

### last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor"
}

### last_stand.gui.game_control.ls_artefacts_controller.PREMIUM_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### last_stand.gui.game_control.ls_artefacts_controller.ProgressPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

QuestConditions(name, description, totalValue, progress)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "description", 
    "name", 
    "progress", 
    "totalValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new QuestConditions object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new QuestConditions object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

### last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.totalValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_artefacts_controller.QuestConditions"
}

### last_stand.gui.game_control.ls_artefacts_controller.Rarity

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

### last_stand.gui.game_control.ls_artefacts_controller.TOTAL_PHASE_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.game_control.ls_artefacts_controller.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.compareBonusesByPriority

- Kind: function
- Signature: (bonus1, bonus2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### last_stand.gui.game_control.ls_artefacts_controller.getArtefactsIndex

- Kind: function
- Signature: (artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.getBlueprintsValue

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.getBonusPriority

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.getFragmentNationID

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.getTokenValue

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.isArtefactQuest

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.ls_artefacts_controller.viewvalues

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

- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._asdict (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._make (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice._replace (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice.amount (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice.currency (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactPrice — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactType — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ArtefactsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.Artefact — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.Artefact.getCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.Artefact — INHERITS → last_stand.gui.game_control.ls_artefacts_controller.Artefact (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.BoostersSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.Currency — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.Currency.convertExternal (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.Currency — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.Currency.currencyExternalName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.Currency — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.Currency.currencyInternalName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.compensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.CustomizationsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.buyItems (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.closeCustomization (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.createCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.destroyCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getAnchorParams (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCamouflages (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getHightlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemByCD (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getItems (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getPaints (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getSelectionMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getStyles (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.highlightRegions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isRegionSelected (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.resetHighlighting (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.selectRegions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.sellItem (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setDOFenabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setDOFparams (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.showCustomization (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.startHighlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.stopHighlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.isOver3dScene (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ILSArtefactsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ILSQuestsUICache — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.IntelligenceBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.format (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getItems (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.getList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.hasIconFormat (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.ItemsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__getFirstQuestProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__handleTokensUpdate (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__onQuestsUpdated (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._LSArtefactsController__updateSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._formatter (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactLimit (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactPrice (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactQuestConditions (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactQuestSkipPrice (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefactTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController._initArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getCountArtefactReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.LSArtefactsController — INHERITS → last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.format (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getBox (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.LootBoxTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.NationalBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor._request (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.OpenArtefactProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.ProgressPointsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._asdict (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._make (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions — DECLARES_METHOD → last_stand.gui.game_control.ls_artefacts_controller.QuestConditions._replace (Runtime class dictionary)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.description (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.name (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.progress (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions — DECLARES_PROPERTY → last_stand.gui.game_control.ls_artefacts_controller.QuestConditions.totalValue (Runtime property descriptor)
- last_stand.gui.game_control.ls_artefacts_controller.QuestConditions — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller.Rarity — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_artefacts_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.ls_artefacts_controller — IMPORTS → Event (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller — IMPORTS → itertools (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller — IMPORTS → nations (Runtime module namespace reference)
- last_stand.gui.game_control.ls_artefacts_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:01Z | runtime_introspection | Read-only REPL inventory: 334 symbols and 328 relationships.
