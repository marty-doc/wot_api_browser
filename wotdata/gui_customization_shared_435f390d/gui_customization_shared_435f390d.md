# gui.customization.shared runtime API

- Module: gui.customization.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:50Z
- Symbols: 296
- Resources: 0

## Runtime symbols

### gui.customization.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "AREA_ID_BY_REGION", 
    "AdditionalPurchaseGroups", 
    "ApplyArea", 
    "Area", 
    "C11N_GUN_APPLY_REGIONS", 
    "C11N_ITEM_TYPE_MAP", 
    "C11N_MASK_REGION", 
    "C11nId", 
    "C11nVehicleListHintChecker", 
    "COMMON_C11N_TYPE_TO_OUTFIT_FIELD_MAP", 
    "CONST_CONTAINER", 
    "CartInfo", 
    "Counter", 
    "Currency", 
    "CustomizationModes", 
    "CustomizationTankPartNames", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "EDITABLE_STYLE_APPLY_TO_ALL_AREAS_TYPES", 
    "EDITABLE_STYLE_IRREMOVABLE_TYPES", 
    "EMPTY_ITEM_ID", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "HIDDEN_CAMOUFLAGE_ID", 
    "HighlightingMode", 
    "IAppLoader", 
    "ICustomizationService", 
    "IEventsCache", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "MAX_USERS_PROJECTION_DECALS", 
    "MODE_TO_C11N_TYPE", 
    "Math", 
    "MoneyForPurchase", 
    "NewC11nSectionHintChecker", 
    "Outfit", 
    "PROJECTION_DECAL_FORM_TO_UI_ID", 
    "PROJECTION_DECAL_IMAGE_FORM_TAG", 
    "PROJECTION_DECAL_TEXT_FORM_TAG", 
    "PURCHASE_ITEMS_ORDER", 
    "ProjectionDecalFormTags", 
    "PurchaseItem", 
    "QUANTITY_LIMITED_CUSTOMIZATION_TYPES", 
    "R", 
    "REGIONS_BY_AREA_ID", 
    "REQ_CRITERIA", 
    "SEASONS_CONSTANTS", 
    "SEASONS_ORDER", 
    "SEASON_IDX_TO_TYPE", 
    "SEASON_TYPE_TO_IDX", 
    "SEASON_TYPE_TO_NAME", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SLOT_TYPE_TO_ANCHOR_TYPE_MAP", 
    "SeasonType", 
    "TankPartIndexes", 
    "TankPartNames", 
    "UNBOUND_VEH_KEY", 
    "VIEW_ALIAS", 
    "VehicleC11nFilterHintChecker", 
    "WindowLayer", 
    "ZERO_MONEY", 
    "_ClassicGroupWrapper", 
    "_EDITED_ITEM_ORDER_SHIFT", 
    "_PurchaseItemRecord", 
    "_QuestGroupWrapper", 
    "_logger", 
    "appliedToFromSlotsIds", 
    "backport", 
    "checkIsFirstProgressionDecalOnVehicle", 
    "chooseMode", 
    "containsVehicleBound", 
    "createCustomizationBaseRequestCriteria", 
    "defaultdict", 
    "dependency", 
    "fromHangarVehicleToWorldCoords", 
    "fromWorldCoordsToHangarVehicle", 
    "g_currentVehicle", 
    "getAncestors", 
    "getAvailableRegions", 
    "getBaseStyleItems", 
    "getCustomizationTankPartName", 
    "getGroupHelper", 
    "getInheritors", 
    "getPurchaseGoldForCredits", 
    "getPurchaseMoneyState", 
    "getPurchaseMoneyStateShortage", 
    "getSingleVehicleForCustomization", 
    "getTotalPurchaseInfo", 
    "getVehiclePartByIdx", 
    "getVehicleSlotParams", 
    "isEmpty", 
    "isOutfitVisuallyEmpty", 
    "isTransactionValid", 
    "isVehicleCanBeCustomized", 
    "logging", 
    "namedtuple", 
    "scaffold", 
    "slotsIdsFromAppliedTo", 
    "typing", 
    "validateOutfitComponent", 
    "vehicles"
  ]
}

### gui.customization.shared.AdditionalPurchaseGroups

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

### gui.customization.shared.ApplyArea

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

### gui.customization.shared.ApplyArea.getAppliedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ApplyArea"
}

### gui.customization.shared.Area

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

### gui.customization.shared.C11N_MASK_REGION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.customization.shared.C11nId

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

### gui.customization.shared.C11nId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.C11nId"
}

### gui.customization.shared.C11nId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.customization.shared.C11nId"
}

### gui.customization.shared.C11nId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.customization.shared.C11nId"
}

### gui.customization.shared.C11nId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.C11nId"
}

### gui.customization.shared.C11nId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.C11nId"
}

### gui.customization.shared.C11nId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.C11nId"
}

### gui.customization.shared.C11nVehicleListHintChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared.C11nVehicleListHintChecker.check

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.C11nVehicleListHintChecker"
}

### gui.customization.shared.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

### gui.customization.shared.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

### gui.customization.shared.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

### gui.customization.shared.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

### gui.customization.shared.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

### gui.customization.shared.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.CONST_CONTAINER"
}

### gui.customization.shared.CartInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CartInfo(totalPrice, selectedCount, boughtCount)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "boughtCount", 
    "selectedCount", 
    "totalPrice"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.customization.shared.CartInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.CartInfo"
}

### gui.customization.shared.CartInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CartInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.customization.shared.CartInfo"
}

### gui.customization.shared.CartInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CartInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.customization.shared.CartInfo"
}

### gui.customization.shared.CartInfo.boughtCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.CartInfo"
}

### gui.customization.shared.CartInfo.selectedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.CartInfo"
}

### gui.customization.shared.CartInfo.totalPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.CartInfo"
}

### gui.customization.shared.Counter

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

### gui.customization.shared.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Counter"
}

### gui.customization.shared.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Counter"
}

### gui.customization.shared.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Counter"
}

### gui.customization.shared.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Counter"
}

### gui.customization.shared.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Counter"
}

### gui.customization.shared.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Counter"
}

### gui.customization.shared.Currency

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

### gui.customization.shared.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Currency"
}

### gui.customization.shared.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Currency"
}

### gui.customization.shared.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Currency"
}

### gui.customization.shared.CustomizationModes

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

### gui.customization.shared.CustomizationTankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "MASK"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartNames"
  ]
}

### gui.customization.shared.CustomizationType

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

### gui.customization.shared.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.customization.shared.GUI_ITEM_TYPE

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

### gui.customization.shared.HIDDEN_CAMOUFLAGE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.customization.shared.HighlightingMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMO_REGIONS", 
    "CAMO_REGIONS_SKIP_TURRET", 
    "PAINT_REGIONS", 
    "REPAINT_REGIONS_MERGED", 
    "WHOLE_VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.customization.shared.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IAppLoader"
}

### gui.customization.shared.ICustomizationService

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

### gui.customization.shared.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.ICustomizationService"
}

### gui.customization.shared.IEventsCache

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

### gui.customization.shared.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IEventsCache"
}

### gui.customization.shared.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.customization.shared.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IExchangeRatesWithDiscountsProvider"
}

### gui.customization.shared.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IExchangeRatesWithDiscountsProvider"
}

### gui.customization.shared.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IExchangeRatesWithDiscountsProvider"
}

### gui.customization.shared.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IExchangeRatesWithDiscountsProvider"
}

### gui.customization.shared.IItemsCache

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

### gui.customization.shared.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IItemsCache"
}

### gui.customization.shared.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IItemsCache"
}

### gui.customization.shared.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IItemsCache"
}

### gui.customization.shared.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IItemsCache"
}

### gui.customization.shared.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IItemsCache"
}

### gui.customization.shared.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.IItemsCache"
}

### gui.customization.shared.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.IItemsCache"
}

### gui.customization.shared.MAX_USERS_PROJECTION_DECALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.customization.shared.MoneyForPurchase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ENOUGH", 
    "ENOUGH_WITH_EXCHANGE", 
    "NOT_ENOUGH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared.NewC11nSectionHintChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared.NewC11nSectionHintChecker.check

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.NewC11nSectionHintChecker"
}

### gui.customization.shared.Outfit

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

### gui.customization.shared.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.customization.shared.Outfit"
}

### gui.customization.shared.ProjectionDecalFormTags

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

### gui.customization.shared.PurchaseItem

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

### gui.customization.shared.PurchaseItem.getOrderKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.PurchaseItem"
}

### gui.customization.shared.REQ_CRITERIA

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

### gui.customization.shared.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

### gui.customization.shared.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

### gui.customization.shared.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

### gui.customization.shared.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

### gui.customization.shared.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

### gui.customization.shared.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

### gui.customization.shared.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.REQ_CRITERIA"
}

### gui.customization.shared.SEASONS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ALL_INDEX", 
    "DESERT", 
    "DESERT_INDEX", 
    "INDICES", 
    "SEASONS", 
    "SUMMER", 
    "SUMMER_INDEX", 
    "WINTER", 
    "WINTER_INDEX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared.SLOT_DEFAULT_ALLOWED_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.customization.shared.SeasonType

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

### gui.customization.shared.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.SeasonType"
}

### gui.customization.shared.TankPartIndexes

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

### gui.customization.shared.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.TankPartIndexes"
}

### gui.customization.shared.TankPartNames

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

### gui.customization.shared.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.TankPartNames"
}

### gui.customization.shared.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.TankPartNames"
}

### gui.customization.shared.UNBOUND_VEH_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.customization.shared.VIEW_ALIAS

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

### gui.customization.shared.VehicleC11nFilterHintChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleC11nFilterHintChecker__appLoader", 
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared.VehicleC11nFilterHintChecker.check

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared.VehicleC11nFilterHintChecker"
}

### gui.customization.shared.WindowLayer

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

### gui.customization.shared._ClassicGroupWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getGroupID", 
    "getGroupName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared._ClassicGroupWrapper.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared._ClassicGroupWrapper"
}

### gui.customization.shared._ClassicGroupWrapper.getGroupName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared._ClassicGroupWrapper"
}

### gui.customization.shared._EDITED_ITEM_ORDER_SHIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.customization.shared._PurchaseItemRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared._QuestGroupWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getGroupID", 
    "getGroupName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.customization.shared._QuestGroupWrapper.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared._QuestGroupWrapper"
}

### gui.customization.shared._QuestGroupWrapper.getGroupName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.customization.shared._QuestGroupWrapper"
}

### gui.customization.shared._logger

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

### gui.customization.shared.appliedToFromSlotsIds

- Kind: function
- Signature: (slotsIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.checkIsFirstProgressionDecalOnVehicle

- Kind: function
- Signature: (vehicleCD, newItemsCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.chooseMode

- Kind: function
- Signature: (itemTypeID, modeId, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.containsVehicleBound

- Kind: function
- Signature: (purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.createCustomizationBaseRequestCriteria

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.defaultdict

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

### gui.customization.shared.fromHangarVehicleToWorldCoords

- Kind: function
- Signature: (hangarVehicleCoords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.fromWorldCoordsToHangarVehicle

- Kind: function
- Signature: (worldCoords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.g_currentVehicle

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

### gui.customization.shared.getAncestors

- Kind: function
- Signature: (intCD, styleDependencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getAvailableRegions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getBaseStyleItems

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getCustomizationTankPartName

- Kind: function
- Signature: (areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getGroupHelper

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getInheritors

- Kind: function
- Signature: (intCD, styleDependencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getPurchaseGoldForCredits

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getPurchaseMoneyState

- Kind: function
- Signature: (price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getPurchaseMoneyStateShortage

- Kind: function
- Signature: (price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getSingleVehicleForCustomization

- Kind: function
- Signature: (customization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getTotalPurchaseInfo

- Kind: function
- Signature: (purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getVehiclePartByIdx

- Kind: function
- Signature: (vehicleDescriptor, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.getVehicleSlotParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.isEmpty

- Kind: function
- Signature: (sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.isOutfitVisuallyEmpty

- Kind: function
- Signature: (oufit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.isTransactionValid

- Kind: function
- Signature: (moneyState, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.isVehicleCanBeCustomized

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.scaffold

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.slotsIdsFromAppliedTo

- Kind: function
- Signature: (appliedTo, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.customization.shared.validateOutfitComponent

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.customization.shared.AdditionalPurchaseGroups — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.ApplyArea — DECLARES_METHOD → gui.customization.shared.ApplyArea.getAppliedCount (Runtime class dictionary)
- gui.customization.shared.ApplyArea — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.customization.shared.C11nId — DECLARES_METHOD → gui.customization.shared.C11nId._asdict (Runtime class dictionary)
- gui.customization.shared.C11nId — DECLARES_METHOD → gui.customization.shared.C11nId._make (Runtime class dictionary)
- gui.customization.shared.C11nId — DECLARES_METHOD → gui.customization.shared.C11nId._replace (Runtime class dictionary)
- gui.customization.shared.C11nId — DECLARES_PROPERTY → gui.customization.shared.C11nId.areaId (Runtime property descriptor)
- gui.customization.shared.C11nId — DECLARES_PROPERTY → gui.customization.shared.C11nId.regionIdx (Runtime property descriptor)
- gui.customization.shared.C11nId — DECLARES_PROPERTY → gui.customization.shared.C11nId.slotType (Runtime property descriptor)
- gui.customization.shared.C11nId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.customization.shared.C11nVehicleListHintChecker — DECLARES_METHOD → gui.customization.shared.C11nVehicleListHintChecker.check (Runtime class dictionary)
- gui.customization.shared.C11nVehicleListHintChecker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.CONST_CONTAINER — DECLARES_METHOD → gui.customization.shared.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER — DECLARES_METHOD → gui.customization.shared.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER — DECLARES_METHOD → gui.customization.shared.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER — DECLARES_METHOD → gui.customization.shared.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER — DECLARES_METHOD → gui.customization.shared.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER — DECLARES_METHOD → gui.customization.shared.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.customization.shared.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.CartInfo — DECLARES_METHOD → gui.customization.shared.CartInfo._asdict (Runtime class dictionary)
- gui.customization.shared.CartInfo — DECLARES_METHOD → gui.customization.shared.CartInfo._make (Runtime class dictionary)
- gui.customization.shared.CartInfo — DECLARES_METHOD → gui.customization.shared.CartInfo._replace (Runtime class dictionary)
- gui.customization.shared.CartInfo — DECLARES_PROPERTY → gui.customization.shared.CartInfo.boughtCount (Runtime property descriptor)
- gui.customization.shared.CartInfo — DECLARES_PROPERTY → gui.customization.shared.CartInfo.selectedCount (Runtime property descriptor)
- gui.customization.shared.CartInfo — DECLARES_PROPERTY → gui.customization.shared.CartInfo.totalPrice (Runtime property descriptor)
- gui.customization.shared.CartInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.customization.shared.Counter — DECLARES_METHOD → gui.customization.shared.Counter.copy (Runtime class dictionary)
- gui.customization.shared.Counter — DECLARES_METHOD → gui.customization.shared.Counter.elements (Runtime class dictionary)
- gui.customization.shared.Counter — DECLARES_METHOD → gui.customization.shared.Counter.fromkeys (Runtime class dictionary)
- gui.customization.shared.Counter — DECLARES_METHOD → gui.customization.shared.Counter.most_common (Runtime class dictionary)
- gui.customization.shared.Counter — DECLARES_METHOD → gui.customization.shared.Counter.subtract (Runtime class dictionary)
- gui.customization.shared.Counter — DECLARES_METHOD → gui.customization.shared.Counter.update (Runtime class dictionary)
- gui.customization.shared.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.customization.shared.Currency — DECLARES_METHOD → gui.customization.shared.Currency.convertExternal (Runtime class dictionary)
- gui.customization.shared.Currency — DECLARES_METHOD → gui.customization.shared.Currency.currencyExternalName (Runtime class dictionary)
- gui.customization.shared.Currency — DECLARES_METHOD → gui.customization.shared.Currency.currencyInternalName (Runtime class dictionary)
- gui.customization.shared.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.shared.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.CustomizationTankPartNames — INHERITS → vehicle_systems.tankStructure.TankPartNames (Runtime class __bases__)
- gui.customization.shared.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.shared.HighlightingMode — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.attachCursor (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.changeSpace (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.createBattle (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.createLobby (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.detachCursor (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.fini (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.getApp (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.handleKey (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.init (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.showLobby (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.customization.shared.IAppLoader — DECLARES_METHOD → gui.customization.shared.IAppLoader.syncCursor (Runtime class dictionary)
- gui.customization.shared.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.buyItems (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.createCtx (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.fini (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getCtx (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getItems (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getPaints (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getStyles (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.init (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.sellItem (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_METHOD → gui.customization.shared.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.customization.shared.ICustomizationService — DECLARES_PROPERTY → gui.customization.shared.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.customization.shared.ICustomizationService — DECLARES_PROPERTY → gui.customization.shared.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.customization.shared.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.clear (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.fini (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getActions (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getCompensation (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getEvents (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getGroups (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getItemAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getRentAction (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.init (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.start (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.stop (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_METHOD → gui.customization.shared.IEventsCache.update (Runtime class dictionary)
- gui.customization.shared.IEventsCache — DECLARES_PROPERTY → gui.customization.shared.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.customization.shared.IEventsCache — DECLARES_PROPERTY → gui.customization.shared.IEventsCache.isStarted (Runtime property descriptor)
- gui.customization.shared.IEventsCache — DECLARES_PROPERTY → gui.customization.shared.IEventsCache.prefetcher (Runtime property descriptor)
- gui.customization.shared.IEventsCache — DECLARES_PROPERTY → gui.customization.shared.IEventsCache.questsProgress (Runtime property descriptor)
- gui.customization.shared.IEventsCache — DECLARES_PROPERTY → gui.customization.shared.IEventsCache.waitForSync (Runtime property descriptor)
- gui.customization.shared.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.customization.shared.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.customization.shared.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.customization.shared.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.customization.shared.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.customization.shared.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.customization.shared.IItemsCache — DECLARES_METHOD → gui.customization.shared.IItemsCache.fini (Runtime class dictionary)
- gui.customization.shared.IItemsCache — DECLARES_METHOD → gui.customization.shared.IItemsCache.init (Runtime class dictionary)
- gui.customization.shared.IItemsCache — DECLARES_METHOD → gui.customization.shared.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.customization.shared.IItemsCache — DECLARES_METHOD → gui.customization.shared.IItemsCache.update (Runtime class dictionary)
- gui.customization.shared.IItemsCache — DECLARES_PROPERTY → gui.customization.shared.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.customization.shared.IItemsCache — DECLARES_PROPERTY → gui.customization.shared.IItemsCache.items (Runtime property descriptor)
- gui.customization.shared.IItemsCache — DECLARES_PROPERTY → gui.customization.shared.IItemsCache.waitForSync (Runtime property descriptor)
- gui.customization.shared.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.customization.shared.MoneyForPurchase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.NewC11nSectionHintChecker — DECLARES_METHOD → gui.customization.shared.NewC11nSectionHintChecker.check (Runtime class dictionary)
- gui.customization.shared.NewC11nSectionHintChecker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit._construct (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit._validateVehicle (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.adjust (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.clear (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.containers (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.copy (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.diff (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.discard (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.getContainer (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.has (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.invalidate (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.isEmpty (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.isEqual (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.items (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.itemsFull (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.pack (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.patch (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.removePreview (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.removeStyle (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.setContainer (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.setSerialNumber (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.slots (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_METHOD → gui.customization.shared.Outfit.slotsData (Runtime class dictionary)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.chassis (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.gun (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.hull (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.id (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.itemsCounter (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.misc (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.modelsSet (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.progressionLevel (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.serialNumber (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.style (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.turret (Runtime property descriptor)
- gui.customization.shared.Outfit — DECLARES_PROPERTY → gui.customization.shared.Outfit.vehicleCD (Runtime property descriptor)
- gui.customization.shared.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.customization.shared.ProjectionDecalFormTags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.PurchaseItem — DECLARES_METHOD → gui.customization.shared.PurchaseItem.getOrderKey (Runtime class dictionary)
- gui.customization.shared.PurchaseItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.REQ_CRITERIA — DECLARES_METHOD → gui.customization.shared.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA — DECLARES_METHOD → gui.customization.shared.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA — DECLARES_METHOD → gui.customization.shared.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA — DECLARES_METHOD → gui.customization.shared.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA — DECLARES_METHOD → gui.customization.shared.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA — DECLARES_METHOD → gui.customization.shared.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA — DECLARES_METHOD → gui.customization.shared.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.customization.shared.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.SEASONS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.SeasonType — DECLARES_METHOD → gui.customization.shared.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.customization.shared.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.TankPartIndexes — DECLARES_METHOD → gui.customization.shared.TankPartIndexes.getName (Runtime class dictionary)
- gui.customization.shared.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.TankPartNames — DECLARES_METHOD → gui.customization.shared.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- gui.customization.shared.TankPartNames — DECLARES_METHOD → gui.customization.shared.TankPartNames.getIdx (Runtime class dictionary)
- gui.customization.shared.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.customization.shared.VehicleC11nFilterHintChecker — DECLARES_METHOD → gui.customization.shared.VehicleC11nFilterHintChecker.check (Runtime class dictionary)
- gui.customization.shared.VehicleC11nFilterHintChecker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.customization.shared._ClassicGroupWrapper — DECLARES_METHOD → gui.customization.shared._ClassicGroupWrapper.getGroupID (Runtime class dictionary)
- gui.customization.shared._ClassicGroupWrapper — DECLARES_METHOD → gui.customization.shared._ClassicGroupWrapper.getGroupName (Runtime class dictionary)
- gui.customization.shared._ClassicGroupWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared._PurchaseItemRecord — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared._QuestGroupWrapper — DECLARES_METHOD → gui.customization.shared._QuestGroupWrapper.getGroupID (Runtime class dictionary)
- gui.customization.shared._QuestGroupWrapper — DECLARES_METHOD → gui.customization.shared._QuestGroupWrapper.getGroupName (Runtime class dictionary)
- gui.customization.shared._QuestGroupWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.customization.shared.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.customization.shared — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.customization.shared — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.customization.shared — IMPORTS → Math (Runtime module namespace reference)
- gui.customization.shared — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.customization.shared — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.customization.shared — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.customization.shared — IMPORTS → logging (Runtime module namespace reference)
- gui.customization.shared — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:15Z | runtime_introspection | Read-only REPL inventory: 296 symbols and 266 relationships.
- 2026-12-13T12:19:50Z | runtime_introspection | Read-only REPL inventory: 296 symbols and 266 relationships.
