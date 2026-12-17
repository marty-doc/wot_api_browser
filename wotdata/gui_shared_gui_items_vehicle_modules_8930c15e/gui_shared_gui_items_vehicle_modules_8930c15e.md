# gui.shared.gui_items.vehicle_modules runtime API

- Module: gui.shared.gui_items.vehicle_modules
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:08Z
- Symbols: 209
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_modules

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ChassisMechanicFactory", 
    "ChassisTypes", 
    "Currency", 
    "ENGINE_MECHANIC_DETECTORS", 
    "EngineMechanicFactory", 
    "FITTING_TYPES", 
    "FittingItem", 
    "GUI_ITEM_TYPE", 
    "GUN_AUTO_RELOAD", 
    "GUN_AUTO_SHOOT", 
    "GUN_CAN_BE_AUTO_RELOAD", 
    "GUN_CAN_BE_AUTO_SHOOT", 
    "GUN_CAN_BE_CLIP", 
    "GUN_CAN_BE_DUAL_GUN", 
    "GUN_CAN_BE_LOW_CHARGE_SHOT", 
    "GUN_CAN_BE_TWIN_GUN", 
    "GUN_CLIP", 
    "GUN_DUAL_GUN", 
    "GUN_MECHANIC_DETECTORS", 
    "GUN_TWIN_GUN", 
    "GunMechanicFactory", 
    "ICONS_MASK", 
    "LOW_CHARGE_SHOT", 
    "MODULE_TYPES_ORDER", 
    "MODULE_TYPES_ORDER_INDICES", 
    "ModulesIconNames", 
    "R", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_TYPES", 
    "SHELL_TYPES_ORDER", 
    "SHELL_TYPES_ORDER_INDICES", 
    "STORE_CONSTANTS", 
    "Shell", 
    "ShellMechanicFactory", 
    "VehicleChassis", 
    "VehicleEngine", 
    "VehicleFuelTank", 
    "VehicleGun", 
    "VehicleModule", 
    "VehicleRadio", 
    "VehicleTurret", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "division", 
    "findFirst", 
    "g_paramsCache", 
    "logging", 
    "nations", 
    "replaceHyphenToUnderscore", 
    "typing", 
    "veh_core", 
    "viewvalues"
  ]
}

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMechanicsChecks"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/chassis_mechanics.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.ChassisTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AUTO_SIEGE", 
    "DEFAULT", 
    "ON_SPOT_ROTATION_WHEELED", 
    "WHEELED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_modules.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.shared.gui_items.vehicle_modules.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.vehicle_modules.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.EngineMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMechanicsChecks"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_modules.EngineMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.EngineMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/engine_mechanics.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FITTING_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ARTEFACT_SLOTS", 
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CHASSIS_FITTING_ITEM_RENDERER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "ENGINE_FITTING_BIG_ITEM_RENDERER", 
    "ENGINE_FITTING_ITEM_RENDERER", 
    "EQUIPMENT", 
    "FITTING_RENDERERS", 
    "GUN_TURRET_FITTING_ITEM_RENDERER", 
    "HANGAR_POPOVER_TOP_MARGIN", 
    "ITEM_TARGETS", 
    "LARGE_POPOVER_WIDTH", 
    "MANDATORY_SLOTS", 
    "MANDATORY_SLOTS_OVERRIDES", 
    "MEDUIM_POPOVER_WIDTH", 
    "MODULE", 
    "MODULE_FITTING_RENDERER_DATA_CLASS_NAME", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "RADIO_FITTING_ITEM_RENDERER", 
    "RESERVES_SLOTS", 
    "RESERVE_FITTING_ITEM_RENDERER", 
    "RESERVE_PARAMS_ITEM_RENDERER", 
    "RESERVE_POPOVER_WIDTH", 
    "RESERVE_SLOT1", 
    "RESERVE_SLOT2", 
    "RESERVE_SLOT3", 
    "SHELL", 
    "SHORT_POPOVER_WIDTH", 
    "STORE_SLOTS", 
    "TARGET_HANGAR", 
    "TARGET_HANGAR_CANT_INSTALL", 
    "TARGET_HANGAR_DUPLICATE", 
    "TARGET_OTHER", 
    "TARGET_VEHICLE", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_CHASSIS_OVERRIDE", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_GUN_OVERRIDE", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "VEHPREVIEW_POPOVER_MIN_AVAILABLE_HEIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_modules.FittingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 89, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.vehicle_modules.FittingItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buyPrice", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem._isEnoughMoney

- Kind: method
- Signature: (cls, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "price", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.fullyConfigured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getBigHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getShopIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.getTarget

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isBoughtForAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isInInventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isInitiallyUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isRemovable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.isUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.mayObtainForMoney

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, money, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.mayPurchaseWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.FittingItem.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.rentInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.restoreInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.FittingItem.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.FittingItem"
}

### gui.shared.gui_items.vehicle_modules.GUI_ITEM_TYPE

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

### gui.shared.gui_items.vehicle_modules.GUN_AUTO_RELOAD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_AUTO_SHOOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_AUTO_RELOAD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_AUTO_SHOOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_CLIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_DUAL_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_LOW_CHARGE_SHOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_CAN_BE_TWIN_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_CLIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_DUAL_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GUN_TWIN_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.GunMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_modules.GunMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.GunMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/gun_mechanics.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.GunMechanicFactory._getMechanicsParams

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.GunMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/gun_mechanics.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.ICONS_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.vehicle_modules.LOW_CHARGE_SHOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.vehicle_modules.ModulesIconNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHASSIS", 
    "ENGINE", 
    "GUN", 
    "RADIO", 
    "TURRET", 
    "WHEELED_CHASSIS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.vehicle_modules.SHELL_MECHANICS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LEGACY", 
    "MODERN", 
    "NON_PIERCING_DAMAGE"
  ], 
  "bases": []
}

### gui.shared.gui_items.vehicle_modules.SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_modules.STORE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_modules.Shell

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_count", 
    "_getAltPrice", 
    "_getFormatLongUserName", 
    "_getShortInfoKey", 
    "_sortByType", 
    "count", 
    "defaultLayoutValue", 
    "getAdvancedTooltipKey", 
    "getBonusIcon", 
    "getGUIEmblemID", 
    "getShellMechanicItems", 
    "getShopIcon", 
    "icon", 
    "isDamageMutable", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernMechanics", 
    "isNonPiercingDamageMechanics", 
    "level", 
    "longUserName", 
    "longUserNameAbbr", 
    "mechanics", 
    "type"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.vehicle_modules.Shell._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buyPrice", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell._getFormatLongUserName

- Kind: method
- Signature: (self, kind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.Shell.defaultLayoutValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.Shell.getAdvancedTooltipKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.getShellMechanicItems

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.Shell.isDamageMutable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.Shell.isModernMechanics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.Shell.isNonPiercingDamageMechanics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.Shell.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.Shell.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.Shell.longUserNameAbbr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.Shell.mechanics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.Shell.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.Shell"
}

### gui.shared.gui_items.vehicle_modules.ShellMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMechanicsChecks"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

### gui.shared.gui_items.vehicle_modules.ShellMechanicFactory._getMechanicsChecks

- Kind: method
- Signature: (cls, guiItem, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.ShellMechanicFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/shell_mechanics.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_getShortInfoKey", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getShopIcon", 
    "hasAutoSiege", 
    "hasMechanic", 
    "iconName", 
    "isInstalled", 
    "isWheeledChassis", 
    "isWheeledOnSpotRotationChassis"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis.hasAutoSiege

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis.hasMechanic

- Kind: method
- Signature: (self, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanic"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis"
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis.isWheeledChassis

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleChassis.isWheeledOnSpotRotationChassis

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleEngine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "getConflictedEquipments", 
    "getInstalledVehicles", 
    "hasMechanic", 
    "iconName", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.vehicle_modules.VehicleEngine.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleEngine.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleEngine.hasMechanic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleEngine.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine"
}

### gui.shared.gui_items.vehicle_modules.VehicleEngine.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleEngine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleFuelTank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getInstalledVehicles", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.vehicle_modules.VehicleFuelTank.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleFuelTank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleFuelTank.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleFuelTank", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_defaultAmmo", 
    "_getDefaultAmmo", 
    "_getMaxAmmo", 
    "_getShortInfoKey", 
    "_maxAmmo", 
    "defaultAmmo", 
    "getDescriptor", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getReloadingType", 
    "hasMechanic", 
    "iconName", 
    "isAutoReloadable", 
    "isAutoReloadableWithBoost", 
    "isAutoShoot", 
    "isClipGun", 
    "isDamageMutable", 
    "isDualGun", 
    "isInstalled", 
    "isLowChargeShotGun", 
    "isNonPiercingDamage", 
    "isTwinGun", 
    "maxAmmo", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.vehicle_modules.VehicleGun._getDefaultAmmo

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun._getMaxAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun._getShortInfoKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.defaultAmmo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.getDescriptor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.getReloadingType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.hasMechanic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoReloadable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoReloadableWithBoost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoShoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isClipGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isDamageMutable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isLowChargeShotGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isNonPiercingDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.isTwinGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.maxAmmo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleGun.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleGun"
}

### gui.shared.gui_items.vehicle_modules.VehicleModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_sortByType", 
    "_vehicleModuleDescriptor", 
    "descriptor", 
    "getBonusIcon", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getModuleMechanicItems", 
    "getShopIcon", 
    "icon", 
    "iconName"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.vehicle_modules.VehicleModule._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleModule.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

### gui.shared.gui_items.vehicle_modules.VehicleModule.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleModule.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleModule.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleModule.getModuleMechanicItems

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleModule.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleModule.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

### gui.shared.gui_items.vehicle_modules.VehicleModule.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleModule"
}

### gui.shared.gui_items.vehicle_modules.VehicleRadio

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getInstalledVehicles", 
    "iconName", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.vehicle_modules.VehicleRadio.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleRadio", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleRadio.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleRadio"
}

### gui.shared.gui_items.vehicle_modules.VehicleRadio.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleRadio", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleTurret

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getInstalledVehicles", 
    "iconName", 
    "isGunCarriage", 
    "isInstalled", 
    "mayInstall"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.vehicle_modules.VehicleTurret.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleTurret.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret"
}

### gui.shared.gui_items.vehicle_modules.VehicleTurret.isGunCarriage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret"
}

### gui.shared.gui_items.vehicle_modules.VehicleTurret.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.VehicleTurret.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_modules.VehicleTurret", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx", 
      "gunCD"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules._logger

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

### gui.shared.gui_items.vehicle_modules.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_modules.viewvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.ChassisMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.ChassisTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.Currency — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Currency — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Currency — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.EngineMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.EngineMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.EngineMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.FITTING_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.FittingItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.GunMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.GunMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.GunMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.GunMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.GunMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.ModulesIconNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.ShellMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.ShellMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.ShellMechanicFactory — INHERITS → gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell._getFormatLongUserName (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell._sortByType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell.getAdvancedTooltipKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell.getShellMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.Shell.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.count (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.defaultLayoutValue (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.icon (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.isModernMechanics (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.isNonPiercingDamageMechanics (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.level (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.longUserName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.longUserNameAbbr (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.mechanics (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.Shell.type (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.Shell — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleChassis._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleChassis.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleChassis.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleChassis.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleChassis.hasAutoSiege (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleChassis.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleChassis.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleChassis.isWheeledChassis (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleChassis.isWheeledOnSpotRotationChassis (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleChassis.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleChassis — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleEngine — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleEngine.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleEngine — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleEngine.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleEngine — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleEngine.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleEngine — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleEngine.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleEngine — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleEngine.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleEngine — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleFuelTank — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleFuelTank.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleFuelTank — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleFuelTank.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleFuelTank — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun._getDefaultAmmo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun._getMaxAmmo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.getReloadingType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoReloadable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoReloadableWithBoost (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isAutoShoot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isClipGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isDualGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isLowChargeShotGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isNonPiercingDamage (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.isTwinGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleGun.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleGun.defaultAmmo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleGun.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleGun.maxAmmo (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleGun.userType (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleGun — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleModule — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleModule._sortByType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleModule.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleModule.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleModule.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleModule.getModuleMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleModule.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleModule — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleModule.descriptor (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleModule — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleModule.icon (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleModule — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleModule.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleModule — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleRadio — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleRadio.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleRadio — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleRadio.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleRadio — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleRadio.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleRadio — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules.VehicleTurret — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleTurret.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleTurret — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleTurret.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleTurret — DECLARES_METHOD → gui.shared.gui_items.vehicle_modules.VehicleTurret.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.vehicle_modules.VehicleTurret — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleTurret.iconName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleTurret — DECLARES_PROPERTY → gui.shared.gui_items.vehicle_modules.VehicleTurret.isGunCarriage (Runtime property descriptor)
- gui.shared.gui_items.vehicle_modules.VehicleTurret — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.vehicle_modules — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_modules — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_modules — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_modules — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_modules — IMPORTS → nations (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_modules — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:08Z | runtime_introspection | Read-only REPL inventory: 209 symbols and 196 relationships.
