# gui.shared.utils.requesters.ItemsRequester runtime API

- Module: gui.shared.utils.requesters.ItemsRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:35Z
- Symbols: 310
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.ItemsRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "BADGES_BLOCK", 
    "BATTLE_PASS_PDATA_KEY", 
    "BigWorld", 
    "CompoundPredicateCondition", 
    "CrewSkinType", 
    "CustomizationDisplayType", 
    "CustomizationInvData", 
    "DO_LOG_BROKEN_SYNC", 
    "GOODIE_STATE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GuiItemsCacheInvalidatorParams", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "IItemsRequester", 
    "ITEM_PRICE_EMPTY", 
    "IVehiclePostProgressionController", 
    "IntCDProtectionRequestCriteria", 
    "IntCDProtector", 
    "InventoryPredicateCondition", 
    "ItemsCollection", 
    "ItemsRequester", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "LOG_WARNING", 
    "LayoutIterator", 
    "Milestones", 
    "NegativeCompoundPredicateCondition", 
    "OrCompoundPredicateCondition", 
    "PredicateCondition", 
    "REQ_CRITERIA", 
    "RESEARCH_CRITERIA", 
    "RequestCriteria", 
    "SeasonType", 
    "SelectDistinctFilter", 
    "SkinInvData", 
    "TYPE_CHECKING", 
    "TankmenStatsCache", 
    "VEHICLE_TAGS", 
    "VehicleCanInstallC11nCriteria", 
    "VehsMultiNationSuitableCriteria", 
    "VehsSuitableCriteria", 
    "_CriteriaCondition", 
    "_hasSuitableC11n", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "checkForTags", 
    "collectGuiItemsCacheInvalidators", 
    "constants", 
    "defaultdict", 
    "dependency", 
    "distributeLoopOverTicks", 
    "dossiers2", 
    "g_playerEvents", 
    "getDiffID", 
    "getTypeOfCompactDescr", 
    "getVehicleSuitablesByType", 
    "isMainInNationGroupSafe", 
    "isPlayerAvatar", 
    "iterVehTypeCDsInNationGroup", 
    "iterVehiclesWithNationGroupInOrder", 
    "iteritems", 
    "itervalues", 
    "lfilter", 
    "listvalues", 
    "logging", 
    "makeIntCompactDescrByID", 
    "namedtuple", 
    "nations", 
    "operator", 
    "range", 
    "synchronizeDicts", 
    "tankmen", 
    "unicode", 
    "vehicle_items_getter", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "wg_async", 
    "wg_await", 
    "zip"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.BADGES_BLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.ItemsRequester.BATTLE_PASS_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.PredicateCondition"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.CrewSkinType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CREW_SKIN", 
    "ITEM_GROUP", 
    "RANGE"
  ], 
  "bases": []
}

### gui.shared.utils.requesters.ItemsRequester.CustomizationDisplayType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FANTASTICAL", 
    "HISTORICAL", 
    "NON_HISTORICAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.CustomizationInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DRESSED", 
    "ITEMS", 
    "NOVELTY_DATA", 
    "OUTFITS", 
    "OUTFITS_POOL", 
    "PROGRESSION", 
    "SERIAL_NUMBERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.DO_LOG_BROKEN_SYNC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.shared.utils.requesters.ItemsRequester.GOODIE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

### gui.shared.utils.requesters.ItemsRequester.GUI_ITEM_TYPE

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

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GuiItemsCacheInvalidatorParams(inventory, invalidate, diff)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "diff", 
    "invalidate", 
    "inventory"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams", 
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

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GuiItemsCacheInvalidatorParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams", 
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

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GuiItemsCacheInvalidatorParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams", 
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

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.diff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams"
}

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.invalidate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams"
}

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.inventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams"
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsCache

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

### gui.shared.utils.requesters.ItemsRequester.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsCache"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsCache", 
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

### gui.shared.utils.requesters.ItemsRequester.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsCache", 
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

### gui.shared.utils.requesters.ItemsRequester.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsCache"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsCache", 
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

### gui.shared.utils.requesters.ItemsRequester.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsCache", 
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

### gui.shared.utils.requesters.ItemsRequester.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsCache"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "achievements20", 
    "anonymizer", 
    "badges", 
    "battlePass", 
    "battleRoyale", 
    "blueprints", 
    "challenges", 
    "doesVehicleExist", 
    "dossiers", 
    "epicMetaGame", 
    "festivity", 
    "freeTankmenBerthsCount", 
    "gameRestrictions", 
    "getAccountDossier", 
    "getBadgeByID", 
    "getBadges", 
    "getBattleRoyaleStats", 
    "getClanInfo", 
    "getCrewSkin", 
    "getDismissedTankmen", 
    "getDogTag", 
    "getInventoryTankmen", 
    "getInventoryTankmenRO", 
    "getItem", 
    "getItemByCD", 
    "getItems", 
    "getItemsAsync", 
    "getLayout", 
    "getLayoutState", 
    "getLayoutsVehicleCopy", 
    "getPreviousItem", 
    "getReceivedBadges", 
    "getServiceRecordCustomization", 
    "getStockVehicle", 
    "getStyles", 
    "getTankman", 
    "getTankmanDossier", 
    "getTankmen", 
    "getTypedItemsByCDs", 
    "getVehPostProgression", 
    "getVehicle", 
    "getVehicleCopy", 
    "getVehicleCopyByCD", 
    "getVehicleDossier", 
    "getVehicleDossiersIterator", 
    "getVehicles", 
    "getWTR", 
    "giftSystem", 
    "goodies", 
    "hasAnyTmanInBarracks", 
    "invalidateCache", 
    "inventory", 
    "onDisconnected", 
    "petSystem", 
    "ranked", 
    "recycleBin", 
    "removeUnsuitableTankmen", 
    "requestUserDossier", 
    "requestUserVehicleDossier", 
    "sessionStats", 
    "shop", 
    "stats", 
    "tankmenInBarracksCount", 
    "tankmenStatsCache", 
    "tokens", 
    "unloadUserDossier", 
    "vehicleRotation"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.achievements20

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.anonymizer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.badges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.battlePass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.battleRoyale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.blueprints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.challenges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.doesVehicleExist

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.dossiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.epicMetaGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.festivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.freeTankmenBerthsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.gameRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBadgeByID

- Kind: method
- Signature: (self, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBattleRoyaleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaType", 
      "databaseID", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getCrewSkin

- Kind: method
- Signature: (self, skinID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skinID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getDismissedTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getInventoryTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getInventoryTankmenRO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItem

- Kind: method
- Signature: (self, itemTypeID, nationID, innationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "nationID", 
      "innationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItemByCD

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "criteria", 
      "nationID", 
      "onlyWithPrices", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItemsAsync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "criteria", 
      "nationID", 
      "onlyWithPrices", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayoutState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayoutsVehicleCopy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ignoreDisabledProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getPreviousItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "invDataIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getReceivedBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlySelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getServiceRecordCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getStockVehicle

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankman

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankmanDossier

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemType, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleCopy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleCopyByCD

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleDossiersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getWTR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.giftSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.hasAnyTmanInBarracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.invalidateCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.inventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.petSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.ranked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.recycleBin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.removeUnsuitableTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "allTankmen", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.requestUserDossier

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.requestUserVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehTypeCompDescr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.sessionStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.shop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.stats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tankmenInBarracksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tankmenStatsCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.unloadUserDossier

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.vehicleRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.getInvalidProgressions

- Kind: method
- Signature: (self, diff, existingIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "existingIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isDisabledFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "settings", 
      "skipRentalIsOver"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isExistsFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.processVehExtData

- Kind: method
- Signature: (self, vehType, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "extData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IntCDProtectionRequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.IntCDProtector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_IntCDProtector__intCDs", 
    "isTriggered", 
    "isUnlinked"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.IntCDProtector.isTriggered

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IntCDProtector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.IntCDProtector.isUnlinked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IntCDProtector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.PredicateCondition"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.ItemsCollection.filter

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 92, 
  "attribute_names": [
    "_AccountItem", 
    "_ItemsRequester__checkFittingItemsSync", 
    "_ItemsRequester__deleteItemFromCache", 
    "_ItemsRequester__getAccountDossierDescr", 
    "_ItemsRequester__getTankmanDossierDescr", 
    "_ItemsRequester__getTankmenIDsForTankman", 
    "_ItemsRequester__getTankmenIDsForVehicle", 
    "_ItemsRequester__getVehicleCDForTankman", 
    "_ItemsRequester__getVehicleDossierDescr", 
    "_ItemsRequester__makeBadge", 
    "_ItemsRequester__makeDismissedTankman", 
    "_ItemsRequester__makeItem", 
    "_ItemsRequester__makeSimpleItem", 
    "_ItemsRequester__makeSimpleItemsByType", 
    "_ItemsRequester__makeTankman", 
    "_ItemsRequester__makeVehicle", 
    "_ItemsRequester__restoreItemCustomState", 
    "_ItemsRequester__vehPostProgressionCtrl", 
    "_invalidateItems", 
    "_invalidateUnlocks", 
    "achievements20", 
    "anonymizer", 
    "badges", 
    "battlePass", 
    "battleRoyale", 
    "blueprints", 
    "challenges", 
    "clear", 
    "doesVehicleExist", 
    "dossiers", 
    "epicMetaGame", 
    "festivity", 
    "fini", 
    "freeTankmenBerthsCount", 
    "gameRestrictions", 
    "getAccountDossier", 
    "getBadgeByID", 
    "getBadges", 
    "getBattleRoyaleStats", 
    "getClanInfo", 
    "getCrewSkin", 
    "getDismissedTankmen", 
    "getDogTag", 
    "getInventoryTankmen", 
    "getInventoryTankmenRO", 
    "getItem", 
    "getItemByCD", 
    "getItems", 
    "getItemsAsync", 
    "getLayout", 
    "getLayoutState", 
    "getLayoutsVehicleCopy", 
    "getPreviousItem", 
    "getReceivedBadges", 
    "getServiceRecordCustomization", 
    "getStockVehicle", 
    "getStyles", 
    "getTankman", 
    "getTankmanDossier", 
    "getTankmen", 
    "getTypedItemsByCDs", 
    "getVehPostProgression", 
    "getVehicle", 
    "getVehicleCopy", 
    "getVehicleCopyByCD", 
    "getVehicleDossier", 
    "getVehicleDossiersIterator", 
    "getVehicles", 
    "getWTR", 
    "giftSystem", 
    "goodies", 
    "hasAnyTmanInBarracks", 
    "invalidateCache", 
    "inventory", 
    "isSynced", 
    "itemsFactory", 
    "onDisconnected", 
    "petSystem", 
    "ranked", 
    "recycleBin", 
    "removeUnsuitableTankmen", 
    "request", 
    "requestUserDossier", 
    "requestUserVehicleDossier", 
    "sessionStats", 
    "shop", 
    "stats", 
    "tankmenInBarracksCount", 
    "tankmenStatsCache", 
    "tokens", 
    "unloadUserDossier", 
    "vehicleRotation"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.IItemsRequester"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__checkFittingItemsSync

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__deleteItemFromCache

- Kind: method
- Signature: (self, cache, uid, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cache", 
      "uid", 
      "itemTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getAccountDossierDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmanDossierDescr

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmenIDsForTankman

- Kind: method
- Signature: (self, tmanData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmenIDsForVehicle

- Kind: method
- Signature: (self, vehData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getVehicleCDForTankman

- Kind: method
- Signature: (self, tmanData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getVehicleDossierDescr

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "badgeID", 
      "badgeData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeDismissedTankman

- Kind: method
- Signature: (self, tmanID, tmanData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanID", 
      "tmanData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2081, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "uid", 
      "playerIsAvatar"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2011, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeSimpleItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeCompDescr", 
      "playerIsAvatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeSimpleItemsByType

- Kind: method
- Signature: (self, itemType, typeCompDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "typeCompDescrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanInvID", 
      "tmanInvData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "typeCompDescr", 
      "vehInvData", 
      "playerIsAvatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__restoreItemCustomState

- Kind: method
- Signature: (self, itemTypeIdx, uid, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "uid", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 2032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._invalidateItems

- Kind: method
- Signature: (self, itemTypeID, uniqueIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "uniqueIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._invalidateUnlocks

- Kind: method
- Signature: (self, unlocked, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unlocked", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.achievements20

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.anonymizer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.badges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.battlePass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.battleRoyale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.blueprints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.challenges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.doesVehicleExist

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.dossiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.epicMetaGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.festivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.freeTankmenBerthsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.gameRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBadgeByID

- Kind: method
- Signature: (self, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBattleRoyaleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaType", 
      "databaseID", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getCrewSkin

- Kind: method
- Signature: (self, skinID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skinID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getDismissedTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getInventoryTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getInventoryTankmenRO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItem

- Kind: method
- Signature: (self, itemTypeID, nationID, innationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "nationID", 
      "innationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItemByCD

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeCompDescr", 
      "playerIsAvatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "criteria", 
      "nationID", 
      "onlyWithPrices", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>", 
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItemsAsync

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayoutState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayoutsVehicleCopy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ignoreDisabledProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getPreviousItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "invDataIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getReceivedBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlySelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getServiceRecordCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getStockVehicle

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankman

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankmanDossier

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemType, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleCopy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleCopyByCD

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleDossiersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getWTR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.giftSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.hasAnyTmanInBarracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.invalidateCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.inventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.petSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.ranked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.recycleBin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.removeUnsuitableTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "allTankmen", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.requestUserDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.requestUserVehicleDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.sessionStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.shop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.stats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tankmenInBarracksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tankmenStatsCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.unloadUserDossier

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.vehicleRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

### gui.shared.utils.requesters.ItemsRequester.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.LayoutIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.LayoutIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.LayoutIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/account_shared.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.Milestones

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.NegativeCompoundPredicateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.NegativeCompoundPredicateCondition.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.NegativeCompoundPredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.PredicateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester._CriteriaCondition"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.PredicateCondition.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.PredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.PredicateCondition.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.PredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA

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

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA", 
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

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA", 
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

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA", 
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

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA", 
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

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA", 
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

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA", 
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

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA", 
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

### gui.shared.utils.requesters.ItemsRequester.RESEARCH_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VEHICLE_TO_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.SeasonType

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

### gui.shared.utils.requesters.ItemsRequester.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.SeasonType", 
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

### gui.shared.utils.requesters.ItemsRequester.SelectDistinctFilter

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

### gui.shared.utils.requesters.ItemsRequester.SkinInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ITEMS", 
    "OUTFITS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_reset", 
    "hasAnyTmanForFill", 
    "hasAnyTmanForReset", 
    "hasJunkTankman", 
    "itemsCache", 
    "setNeedUpdate", 
    "setResetFillEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/tankmen_stats_cache.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasAnyTmanForFill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/tankmen_stats_cache.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasAnyTmanForReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/tankmen_stats_cache.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasJunkTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/tankmen_stats_cache.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.setNeedUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/tankmen_stats_cache.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.setResetFillEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/tankmen_stats_cache.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/tankmen_stats_cache.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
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

### gui.shared.utils.requesters.ItemsRequester.VehicleCanInstallC11nCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_selectAllSuitableItemsByVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria._selectAllSuitableItemsByVehicle

- Kind: method
- Signature: (self, vehicle, itemTypeID, outSuitableCompDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "itemTypeID", 
      "outSuitableCompDescrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_selectAllSuitableItemsByVehicle", 
    "_selectAllSuitableItemsByVehicleDescr"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria._selectAllSuitableItemsByVehicle

- Kind: method
- Signature: (self, vehicle, itemTypeID, outSuitableCompDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "itemTypeID", 
      "outSuitableCompDescrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria._selectAllSuitableItemsByVehicleDescr

- Kind: method
- Signature: (vehicleDescr, itemTypeID, outSuitableCompDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleDescr", 
      "itemTypeID", 
      "outSuitableCompDescrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester._CriteriaCondition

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

### gui.shared.utils.requesters.ItemsRequester._hasSuitableC11n

- Kind: function
- Signature: (vehicle, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "items"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester._logger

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

### gui.shared.utils.requesters.ItemsRequester.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.checkForTags

- Kind: function
- Signature: (vTags, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vTags", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.collectGuiItemsCacheInvalidators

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.defaultdict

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
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.distributeLoopOverTicks

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.shared.utils.requesters.ItemsRequester.getDiffID

- Kind: function
- Signature: (itemdID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemdID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.getVehicleSuitablesByType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehDescr", 
      "itemTypeId", 
      "turretPID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.isMainInNationGroupSafe

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.iterVehTypeCDsInNationGroup

- Kind: function
- Signature: (requestVehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "requestVehTypeCD"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.iterVehiclesWithNationGroupInOrder

- Kind: function
- Signature: (vehTypeCompDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehTypeCompDescrs"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.iteritems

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

### gui.shared.utils.requesters.ItemsRequester.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.lfilter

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

### gui.shared.utils.requesters.ItemsRequester.listvalues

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

### gui.shared.utils.requesters.ItemsRequester.makeIntCompactDescrByID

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

### gui.shared.utils.requesters.ItemsRequester.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.ItemsRequester.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.range"
}

### gui.shared.utils.requesters.ItemsRequester.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.range"
}

### gui.shared.utils.requesters.ItemsRequester.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.range"
}

### gui.shared.utils.requesters.ItemsRequester.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### gui.shared.utils.requesters.ItemsRequester.viewitems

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

### gui.shared.utils.requesters.ItemsRequester.viewvalues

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

### gui.shared.utils.requesters.ItemsRequester.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.ItemsRequester.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition — INHERITS → gui.shared.utils.requesters.ItemsRequester.PredicateCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.CustomizationDisplayType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.CustomizationInvData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._make (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.diff (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.invalidate (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.inventory (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.doesVehicleExist (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.freeTankmenBerthsCount (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBadgeByID (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBadges (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBattleRoyaleStats (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getClanInfo (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getCrewSkin (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getDismissedTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getDogTag (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getInventoryTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getInventoryTankmenRO (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItemByCD (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItems (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItemsAsync (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayoutsVehicleCopy (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getReceivedBadges (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getServiceRecordCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getStockVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getStyles (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankmanDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTypedItemsByCDs (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleCopy (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleCopyByCD (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleDossiersIterator (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getWTR (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.hasAnyTmanInBarracks (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.invalidateCache (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.removeUnsuitableTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.requestUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.requestUserVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tankmenInBarracksCount (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.unloadUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.achievements20 (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.anonymizer (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.badges (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.battlePass (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.battleRoyale (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.blueprints (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.challenges (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.dossiers (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.epicMetaGame (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.festivity (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.gameRestrictions (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.giftSystem (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.inventory (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.petSystem (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.ranked (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.recycleBin (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.sessionStats (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.shop (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.stats (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tankmenStatsCache (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tokens (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.IItemsRequester.vehicleRotation (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IntCDProtectionRequestCriteria — INHERITS → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IntCDProtector — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IntCDProtector.isTriggered (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IntCDProtector — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.IntCDProtector.isUnlinked (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IntCDProtector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition — INHERITS → gui.shared.utils.requesters.ItemsRequester.PredicateCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.ItemsCollection — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsCollection.filter (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsCollection — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__checkFittingItemsSync (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__deleteItemFromCache (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getAccountDossierDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmanDossierDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmenIDsForTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmenIDsForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getVehicleCDForTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getVehicleDossierDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeBadge (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeDismissedTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeSimpleItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeSimpleItemsByType (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__restoreItemCustomState (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._invalidateItems (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester._invalidateUnlocks (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.doesVehicleExist (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.fini (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.freeTankmenBerthsCount (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBadgeByID (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBadges (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBattleRoyaleStats (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getClanInfo (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getCrewSkin (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getDismissedTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getDogTag (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getInventoryTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getInventoryTankmenRO (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItemByCD (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItems (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItemsAsync (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayoutsVehicleCopy (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getReceivedBadges (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getServiceRecordCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getStockVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getStyles (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankmanDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTypedItemsByCDs (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleCopy (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleCopyByCD (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleDossiersIterator (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getWTR (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.hasAnyTmanInBarracks (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.invalidateCache (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.isSynced (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.removeUnsuitableTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.request (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.requestUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.requestUserVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tankmenInBarracksCount (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.unloadUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.achievements20 (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.anonymizer (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.badges (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.battlePass (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.battleRoyale (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.blueprints (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.challenges (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.dossiers (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.epicMetaGame (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.festivity (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.gameRestrictions (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.giftSystem (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.inventory (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.petSystem (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.ranked (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.recycleBin (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.sessionStats (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.shop (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.stats (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tankmenStatsCache (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tokens (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.ItemsRequester.vehicleRotation (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester — INHERITS → skeletons.gui.shared.utils.IItemsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.LayoutIterator — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.LayoutIterator.next (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.LayoutIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.NegativeCompoundPredicateCondition — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.NegativeCompoundPredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.NegativeCompoundPredicateCondition — INHERITS → gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition — INHERITS → gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.PredicateCondition — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.PredicateCondition.getIntCDProtector (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.PredicateCondition — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.PredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.PredicateCondition — INHERITS → gui.shared.utils.requesters.ItemsRequester._CriteriaCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.RESEARCH_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.RequestCriteria.getConditions (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.RequestCriteria.conditions (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.SeasonType — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.SelectDistinctFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.SkinInvData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache._reset (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasAnyTmanForFill (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasAnyTmanForReset (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasJunkTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.setNeedUpdate (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.setResetFillEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.update (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.VehicleCanInstallC11nCriteria — INHERITS → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria._selectAllSuitableItemsByVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria — INHERITS → gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria._selectAllSuitableItemsByVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria._selectAllSuitableItemsByVehicleDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria — INHERITS → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester._CriteriaCondition — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.range — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.range — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.range.count (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.range — DECLARES_METHOD → gui.shared.utils.requesters.ItemsRequester.range.index (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.range — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.range.start (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.range — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.range.step (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.range — DECLARES_PROPERTY → gui.shared.utils.requesters.ItemsRequester.range.stop (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.ItemsRequester — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → constants (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → dossiers2 (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → gui.shared.utils.requesters.vehicle_items_getter (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → nations (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:35Z | runtime_introspection | Read-only REPL inventory: 310 symbols and 287 relationships.
