# gui.veh_post_progression.models.modifications runtime API

- Module: gui.veh_post_progression.models.modifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:38Z
- Symbols: 128
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.models.modifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ACTION_TYPES", 
    "EXT_MONEY_UNDEFINED", 
    "EXT_MONEY_ZERO_CREDITS", 
    "Enum", 
    "ExtendedGuiItemEconomyCode", 
    "ExtendedMoney", 
    "FeatureModItem", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IItemsCache", 
    "KPI", 
    "MultiModsItem", 
    "PAIR_TYPES", 
    "PostProgressionActionItem", 
    "PostProgressionActionState", 
    "PostProgressionActionTooltip", 
    "PurchaseCheckResult", 
    "PurchaseProvider", 
    "R", 
    "ROLESLOT_FEATURE", 
    "RoleSlotModItem", 
    "SimpleModItem", 
    "SlotCategories", 
    "VALID_CHECK_RESULT", 
    "_ACTION_RES_STUB", 
    "_ACTION_TYPE_TO_MODEL", 
    "_ActionByNameFactory", 
    "_ActionByTypeFactory", 
    "_IDX_TO_PAIR_TYPE", 
    "_NOT_PURCHASED_IDX", 
    "_PAIR_TYPE_TO_IDX", 
    "_STATE_TO_RESTRICTION", 
    "collectKpi", 
    "dependency", 
    "first", 
    "getActionModel", 
    "getPostProgressionPrice", 
    "typing", 
    "unique", 
    "vehicles"
  ]
}

### gui.veh_post_progression.models.modifications.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.veh_post_progression.models.modifications.EXT_MONEY_UNDEFINED

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.modifications.EXT_MONEY_ZERO_CREDITS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.veh_post_progression.models.modifications.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.modifications.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.ExtendedGuiItemEconomyCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPOUND_PRICE", 
    "MOD_PERSISTENT", 
    "MULTI_NOT_EMPTY", 
    "MULTI_NOT_EXISTS", 
    "MULTI_NOT_PURCHASED", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_FREE_XP", 
    "NOT_ENOUGH_VEH_XP", 
    "NOT_ENOUGH_XP", 
    "STEP_LOCKED", 
    "STEP_RECIEVED", 
    "STEP_RESTRICTED", 
    "XP_COMPOUND_PRICE"
  ], 
  "bases": [
    "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
  ]
}

### gui.veh_post_progression.models.modifications.ExtendedMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.veh_post_progression.models.modifications.ExtendedMoney.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney"
}

### gui.veh_post_progression.models.modifications.ExtendedMoney.isXPCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.ExtendedMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.ExtendedMoney.vehXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney"
}

### gui.veh_post_progression.models.modifications.ExtendedMoney.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.ExtendedMoney"
}

### gui.veh_post_progression.models.modifications.FeatureModItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FeatureModItem__isDisabled", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "getActiveID", 
    "isDisabled", 
    "isFeatureAction"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
  ]
}

### gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultState

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.FeatureModItem.getActiveID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.FeatureModItem.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.FeatureModItem.isFeatureAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.FeatureModItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.GUI_ITEM_TYPE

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

### gui.veh_post_progression.models.modifications.IItemsCache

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

### gui.veh_post_progression.models.modifications.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

### gui.veh_post_progression.models.modifications.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache", 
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

### gui.veh_post_progression.models.modifications.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache", 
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

### gui.veh_post_progression.models.modifications.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

### gui.veh_post_progression.models.modifications.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache", 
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

### gui.veh_post_progression.models.modifications.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache", 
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

### gui.veh_post_progression.models.modifications.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.IItemsCache"
}

### gui.veh_post_progression.models.modifications.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.modifications.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

### gui.veh_post_progression.models.modifications.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

### gui.veh_post_progression.models.modifications.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

### gui.veh_post_progression.models.modifications.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

### gui.veh_post_progression.models.modifications.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

### gui.veh_post_progression.models.modifications.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

### gui.veh_post_progression.models.modifications.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

### gui.veh_post_progression.models.modifications.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.KPI"
}

### gui.veh_post_progression.models.modifications.MultiModsItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_MultiModsItem__fillModifications", 
    "_MultiModsItem__getModificationByID", 
    "_MultiModsItem__getStateCheckResult", 
    "_MultiModsItem__idToIdx", 
    "_MultiModsItem__modifications", 
    "_MultiModsItem__purchasedIdx", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "getActiveID", 
    "getInnerIdx", 
    "getInnerPairType", 
    "getKpi", 
    "getModificationByID", 
    "getPurchasedID", 
    "getPurchasedIdx", 
    "getPurchasedModification", 
    "getServerAction", 
    "isMultiAction", 
    "isPurchased", 
    "mayDiscardInner", 
    "mayPurchaseInner", 
    "mayPurchaseInnerWithExchange", 
    "modifications"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
  ]
}

### gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__fillModifications

- Kind: method
- Signature: (self, parentStepID, descriptor, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "parentStepID", 
      "descriptor", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__getModificationByID

- Kind: method
- Signature: (self, modificationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__getStateCheckResult

- Kind: method
- Signature: (self, modificationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultState

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.getActiveID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.getInnerIdx

- Kind: method
- Signature: (self, modificationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.getInnerPairType

- Kind: method
- Signature: (self, modificationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.getKpi

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.getModificationByID

- Kind: method
- Signature: (self, modificationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modificationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.getServerAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "factory", 
      "vehicle", 
      "modID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.isMultiAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.isPurchased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.mayDiscardInner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.mayPurchaseInner

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "balance", 
      "modificationID", 
      "ignoreState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.mayPurchaseInnerWithExchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "balance", 
      "creditsRate", 
      "modificationID", 
      "ignoreState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.MultiModsItem.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.MultiModsItem"
}

### gui.veh_post_progression.models.modifications.PAIR_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FIRST", 
    "NOT_SET", 
    "SECOND"
  ], 
  "bases": []
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_descriptor", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "_getStateCheckResult", 
    "_parentStepID", 
    "_price", 
    "_state", 
    "_tooltip", 
    "actionID", 
    "actionType", 
    "getActiveID", 
    "getCategories", 
    "getImageName", 
    "getKpi", 
    "getLocName", 
    "getLocNameRes", 
    "getLocSplitNameRes", 
    "getPrice", 
    "getServerAction", 
    "getSlotCategory", 
    "getState", 
    "getTechName", 
    "getTooltip", 
    "isChangeable", 
    "isDisabled", 
    "isFeatureAction", 
    "isMultiAction", 
    "isPersistent", 
    "isSelectable", 
    "itemTypeID", 
    "itemTypeName", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "parentStepID"
  ], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseProvider"
  ]
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultState

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem._getStateCheckResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.actionID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.actionType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getActiveID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getCategories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getImageName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getKpi

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocNameRes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocSplitNameRes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getServerAction

- Kind: method
- Signature: (self, factory, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factory", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getSlotCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getTechName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isChangeable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isFeatureAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isMultiAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isPersistent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.isSelectable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.mayPurchase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "balance", 
      "ignoreState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.mayPurchaseWithExchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "balance", 
      "creditsRate", 
      "ignoreState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PostProgressionActionItem.parentStepID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
}

### gui.veh_post_progression.models.modifications.PostProgressionActionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHANGEABLE", 
    "PERSISTENT", 
    "SELECTABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.veh_post_progression.models.modifications.PostProgressionActionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FEATURE", 
    "MULTIMOD", 
    "ROLESLOT", 
    "SIMPLEMOD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.veh_post_progression.models.modifications.PurchaseCheckResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
  ]
}

### gui.veh_post_progression.models.modifications.PurchaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EXCHANGE_PROCESSORS", 
    "_PurchaseProvider__wallet", 
    "isEnoughMoney", 
    "mayConsume", 
    "mayConsumeWithExhange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.modifications.PurchaseProvider.isEnoughMoney

- Kind: method
- Signature: (cls, balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PurchaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "balance", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PurchaseProvider.mayConsume

- Kind: method
- Signature: (cls, balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PurchaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "balance", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.PurchaseProvider.mayConsumeWithExhange

- Kind: method
- Signature: (cls, balance, price, creditsRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.PurchaseProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "balance", 
      "price", 
      "creditsRate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.ROLESLOT_FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.veh_post_progression.models.modifications.RoleSlotModItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RoleSlotModItem__applyDynamicSlotCategory", 
    "_RoleSlotModItem__itemsCache", 
    "_RoleSlotModItem__slotCategory", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "getServerAction", 
    "getSlotCategory"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications.FeatureModItem"
  ]
}

### gui.veh_post_progression.models.modifications.RoleSlotModItem._RoleSlotModItem__applyDynamicSlotCategory

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultState

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.RoleSlotModItem.getServerAction

- Kind: method
- Signature: (self, factory, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factory", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.RoleSlotModItem.getSlotCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.RoleSlotModItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.SimpleModItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SimpleModItem__applyExternalPrice", 
    "_getDefaultPrice", 
    "_getDefaultState", 
    "_getDefaultTooltip", 
    "getKpi"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications.PostProgressionActionItem"
  ]
}

### gui.veh_post_progression.models.modifications.SimpleModItem._SimpleModItem__applyExternalPrice

- Kind: method
- Signature: (self, externalPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalPrice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultState

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.SimpleModItem.getKpi

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications.SimpleModItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.modifications.VALID_CHECK_RESULT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
}

### gui.veh_post_progression.models.modifications._ActionByNameFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_nameToType", 
    "construct"
  ], 
  "bases": [
    "gui.veh_post_progression.models.modifications._ActionByTypeFactory"
  ]
}

### gui.veh_post_progression.models.modifications._ActionByNameFactory.construct

- Kind: method
- Signature: (self, parentStepID, descriptor, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications._ActionByNameFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "parentStepID", 
      "descriptor", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications._ActionByTypeFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_construct", 
    "_producedType", 
    "construct"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.modifications._ActionByTypeFactory._construct

- Kind: method
- Signature: (cls, producedType, parentStepID, descriptor, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications._ActionByTypeFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "producedType", 
      "parentStepID", 
      "descriptor", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications._ActionByTypeFactory.construct

- Kind: method
- Signature: (self, parentStepID, descriptor, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.modifications._ActionByTypeFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "parentStepID", 
      "descriptor", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications._NOT_PURCHASED_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.veh_post_progression.models.modifications.collectKpi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descriptor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.first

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

### gui.veh_post_progression.models.modifications.getActionModel

- Kind: function
- Signature: (parentStepID, stepActionInfo, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "parentStepID", 
      "stepActionInfo", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.getPostProgressionPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "priceTag", 
      "vehType", 
      "priceContainer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/post_progression_prices_common.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.modifications.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.veh_post_progression.models.modifications.Enum — DECLARES_METHOD → gui.veh_post_progression.models.modifications.Enum._convert (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.ExtendedGuiItemEconomyCode — INHERITS → gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.modifications.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.modifications.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.ExtendedMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.FeatureModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.FeatureModItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.FeatureModItem.getActiveID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.FeatureModItem.isDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.FeatureModItem.isFeatureAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.FeatureModItem — INHERITS → gui.veh_post_progression.models.modifications.PostProgressionActionItem (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.IItemsCache — DECLARES_METHOD → gui.veh_post_progression.models.modifications.IItemsCache.fini (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.IItemsCache — DECLARES_METHOD → gui.veh_post_progression.models.modifications.IItemsCache.init (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.IItemsCache — DECLARES_METHOD → gui.veh_post_progression.models.modifications.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.IItemsCache — DECLARES_METHOD → gui.veh_post_progression.models.modifications.IItemsCache.update (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.IItemsCache — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.IItemsCache — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.IItemsCache.items (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.IItemsCache — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.IItemsCache.waitForSync (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_METHOD → gui.veh_post_progression.models.modifications.KPI.getDescriptionR (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_METHOD → gui.veh_post_progression.models.modifications.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.KPI.isDebuff (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.KPI.isPositive (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.KPI.name (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.KPI.situational (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.KPI.specValue (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.KPI.type (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.KPI.value (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.KPI.vehicleTypes (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__fillModifications (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__getModificationByID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem._MultiModsItem__getStateCheckResult (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.getActiveID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.getInnerIdx (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.getInnerPairType (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.getKpi (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.getModificationByID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedIdx (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.getPurchasedModification (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.getServerAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.isMultiAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.isPurchased (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.mayDiscardInner (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.mayPurchaseInner (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.MultiModsItem.mayPurchaseInnerWithExchange (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.MultiModsItem — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.MultiModsItem.modifications (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.MultiModsItem — INHERITS → gui.veh_post_progression.models.modifications.PostProgressionActionItem (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem._getStateCheckResult (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getActiveID (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getCategories (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getImageName (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getKpi (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocName (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocNameRes (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getLocSplitNameRes (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getServerAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getSlotCategory (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getTechName (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.getTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.isChangeable (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.isDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.isFeatureAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.isMultiAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.isPersistent (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.isSelectable (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.mayPurchase (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PostProgressionActionItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.PostProgressionActionItem.actionID (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.PostProgressionActionItem.actionType (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.PostProgressionActionItem.itemTypeID (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.PostProgressionActionItem.itemTypeName (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — DECLARES_PROPERTY → gui.veh_post_progression.models.modifications.PostProgressionActionItem.parentStepID (Runtime property descriptor)
- gui.veh_post_progression.models.modifications.PostProgressionActionItem — INHERITS → gui.veh_post_progression.models.purchase.PurchaseProvider (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.PostProgressionActionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.PostProgressionActionTooltip — INHERITS → enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.PurchaseCheckResult — INHERITS → gui.veh_post_progression.models.purchase.PurchaseCheckResult (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.PurchaseProvider — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PurchaseProvider.isEnoughMoney (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PurchaseProvider — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PurchaseProvider.mayConsume (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PurchaseProvider — DECLARES_METHOD → gui.veh_post_progression.models.modifications.PurchaseProvider.mayConsumeWithExhange (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.PurchaseProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.RoleSlotModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.RoleSlotModItem._RoleSlotModItem__applyDynamicSlotCategory (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.RoleSlotModItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.RoleSlotModItem.getServerAction (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.RoleSlotModItem.getSlotCategory (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.RoleSlotModItem — INHERITS → gui.veh_post_progression.models.modifications.FeatureModItem (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.SimpleModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.SimpleModItem._SimpleModItem__applyExternalPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultPrice (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.SimpleModItem._getDefaultTooltip (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem — DECLARES_METHOD → gui.veh_post_progression.models.modifications.SimpleModItem.getKpi (Runtime class dictionary)
- gui.veh_post_progression.models.modifications.SimpleModItem — INHERITS → gui.veh_post_progression.models.modifications.PostProgressionActionItem (Runtime class __bases__)
- gui.veh_post_progression.models.modifications.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications._ActionByNameFactory — DECLARES_METHOD → gui.veh_post_progression.models.modifications._ActionByNameFactory.construct (Runtime class dictionary)
- gui.veh_post_progression.models.modifications._ActionByNameFactory — INHERITS → gui.veh_post_progression.models.modifications._ActionByTypeFactory (Runtime class __bases__)
- gui.veh_post_progression.models.modifications._ActionByTypeFactory — DECLARES_METHOD → gui.veh_post_progression.models.modifications._ActionByTypeFactory._construct (Runtime class dictionary)
- gui.veh_post_progression.models.modifications._ActionByTypeFactory — DECLARES_METHOD → gui.veh_post_progression.models.modifications._ActionByTypeFactory.construct (Runtime class dictionary)
- gui.veh_post_progression.models.modifications._ActionByTypeFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.modifications — EXPOSES_RUNTIME_INSTANCE → gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.veh_post_progression.models.modifications — EXPOSES_RUNTIME_INSTANCE → gui.veh_post_progression.models.purchase.PurchaseCheckResult (Instance found in module global namespace)
- gui.veh_post_progression.models.modifications — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.veh_post_progression.models.modifications — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.veh_post_progression.models.modifications — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:38Z | runtime_introspection | Read-only REPL inventory: 128 symbols and 121 relationships.
