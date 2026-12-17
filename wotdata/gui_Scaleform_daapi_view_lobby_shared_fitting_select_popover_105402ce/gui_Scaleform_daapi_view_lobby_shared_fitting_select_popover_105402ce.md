# gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:34:10Z
- Symbols: 320
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "CommonFittingSelectPopover", 
    "EXTRA_MODULE_INFO", 
    "FITTING_MODULES", 
    "FITTING_TYPES", 
    "FittingItem", 
    "FittingSelectPopoverMeta", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_INDICES", 
    "GUI_ITEM_TYPE_NAMES", 
    "IItemsCache", 
    "ISettingsCore", 
    "ItemsActionsFactory", 
    "MENU", 
    "ModuleFittingSelectPopover", 
    "PopoverLogicProvider", 
    "REQ_CRITERIA", 
    "TOOLTIPS_CONSTANTS", 
    "VehicleDescriptor", 
    "_HangarLogicProvider", 
    "_PARAMS_LISTS", 
    "_POPOVER_FIRST_TAB_IDX", 
    "_POPOVER_SECOND_TAB_IDX", 
    "_PreviewLogicProvider", 
    "_TAB_IDS", 
    "_convertTarget", 
    "_extendByModuleData", 
    "_formatValuesString", 
    "_getInstallReason", 
    "_getStatus", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "dependency", 
    "fittingSelectModuleExtenders", 
    "formatModuleParamName", 
    "formatParameter", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "getItemPricesVOWithReason", 
    "getTypeInfoByName", 
    "i18n", 
    "logging", 
    "params_helper", 
    "shared_events", 
    "str_builder", 
    "text_styles", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_TABS", 
    "_TAB_IDX", 
    "_dispose", 
    "_getCommonData", 
    "_getDescText", 
    "_getInitialTabIndex", 
    "_getTabsData", 
    "_getVehicle", 
    "_populate", 
    "_prepareInitialData", 
    "_saveTabIndex", 
    "setCurrentTab", 
    "setVehicleModule", 
    "showModuleInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getCommonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getDescText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getInitialTabIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getTabsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._prepareInitialData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._saveTabIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.setCurrentTab

- Kind: method
- Signature: (self, tabIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.setVehicleModule

- Kind: method
- Signature: (self, newId, oldId, isRemove)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newId", 
      "oldId", 
      "isRemove"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.showModuleInfo

- Kind: method
- Signature: (self, moduleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.EXTRA_MODULE_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FITTING_TYPES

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._isEnoughMoney

- Kind: method
- Signature: (cls, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.fullyConfigured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBigHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getShopIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getTarget

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isBoughtForAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInInventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInitiallyUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRemovable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayObtainForMoney

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, money, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayPurchaseWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.rentInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.restoreInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_updateS", 
    "buyVehicleModule", 
    "listOverlayClosed", 
    "onManageBattleAbilitiesClicked", 
    "setAutoRearm", 
    "setCurrentTab", 
    "setVehicleModule", 
    "showModuleInfo", 
    "upgradeVehicleModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.as_updateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.buyVehicleModule

- Kind: method
- Signature: (self, moduleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.listOverlayClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setAutoRearm

- Kind: method
- Signature: (self, autoRearm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "autoRearm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setCurrentTab

- Kind: method
- Signature: (self, tabIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setVehicleModule

- Kind: method
- Signature: (self, newId, oldId, isRemove)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newId", 
      "oldId", 
      "isRemove"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.showModuleInfo

- Kind: method
- Signature: (self, moduleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.upgradeVehicleModule

- Kind: method
- Signature: (self, moduleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FittingSelectPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Kind: method
- Signature: (cls, errCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "errCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2533, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getSlotIndex", 
    "_itemsCache", 
    "_prepareInitialData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover._getSlotIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover._prepareInitialData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PopoverLogicProvider__extendByTypeSpecificData", 
    "_buildCommonModuleData", 
    "_buildList", 
    "_buildModuleData", 
    "_getItemsSortingKey", 
    "_getSpecificCriteria", 
    "_getSuitableItems", 
    "_itemsCache", 
    "_settingsCore", 
    "dispose", 
    "getDevices", 
    "getSelectedIdx", 
    "setModule", 
    "setTab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._PopoverLogicProvider__extendByTypeSpecificData

- Kind: method
- Signature: (self, moduleData, vehicleModule)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "moduleData", 
      "vehicleModule"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildCommonModuleData

- Kind: method
- Signature: (self, module, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "module", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildModuleData

- Kind: method
- Signature: (self, vehicleModule, isInstalledInSlot, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleModule", 
      "isInstalledInSlot", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getItemsSortingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getSpecificCriteria

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getSuitableItems

- Kind: method
- Signature: (self, typeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.getDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.setModule

- Kind: method
- Signature: (self, newId, oldId, isRemove)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newId", 
      "oldId", 
      "isRemove"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.setTab

- Kind: method
- Signature: (self, tabIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 138, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Kind: method
- Signature: (self, optDevicesLayouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__computeWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Kind: method
- Signature: (self, effectGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectGroup"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Kind: method
- Signature: (self, extData, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extData", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "vehMode", 
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__installGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Kind: method
- Signature: (self, turrets, chassis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "turrets", 
      "chassis"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Kind: method
- Signature: (self, hullDescr, callable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hullDescr", 
      "callable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Kind: method
- Signature: (self, shotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Kind: method
- Signature: (self, gunShotPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunShotPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Kind: method
- Signature: (self, turretPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "turretPosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onAnyApp", 
      "updateDescrAttrs"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._rebuildOptDevSlotsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._updateSupplySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeGunShotIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeGunShotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeTurretPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyDescrModifyAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyModificationsAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyOptDevFactorsForAspect

- Kind: method
- Signature: (self, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.boundingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.chassisCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.clipReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.computeBaseInvisibility

- Kind: method
- Signature: (self, crewFactor, camouflageId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "crewFactor", 
      "camouflageId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.customRoleSlotTypeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.defaultMaxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getComponentsByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeName", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getCost

- Kind: method
- Signature: (self, itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemPrices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getHitTesterManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getMaxRepairCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getModificationsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getOptDevSupplySlot

- Kind: method
- Signature: (self, optDevCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getPostProgressionDynAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getPostProgressionModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "styleName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.gunReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasAutoSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasBurnout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasBurst

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasDualAccuracy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasHydraulicChassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasRocketAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasStagedJetBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasTurboshaftEngine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasWheeledDash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installCustomRoleSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "customRoleSlotTypeId", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installEnhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enhancements", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modificationIDs", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isAutoShootGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isDualgunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isPitchHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isTwinGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isUnlimitedClipVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledOnMoveRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledOnSpotRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isYawHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.iterOptDevsWithSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.keepPrereqs

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maxHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallOptionalDevice

- Kind: method
- Signature: (self, compactDescr, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maySwapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.minHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.onSiegeStateChanged

- Kind: method
- Signature: (self, siegeMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "siegeMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newPhysic", 
      "styleName"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.rebuildAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.removeOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.rollingFriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setCamouflage

- Kind: method
- Signature: (self, position, camouflageID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "camouflageID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setPlayerEmblem

- Kind: method
- Signature: (self, position, emblemID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "emblemID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setPlayerInscription

- Kind: method
- Signature: (self, position, inscriptionID, startTime, durationDays, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "position", 
      "inscriptionID", 
      "startTime", 
      "durationDays", 
      "color"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.shootExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.swapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildModuleData", 
    "setModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider._buildModuleData

- Kind: method
- Signature: (self, vehicleModule, isInstalledInSlot, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleModule", 
      "isInstalledInSlot", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider.setModule

- Kind: method
- Signature: (self, newId, oldId, isRemove)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newId", 
      "oldId", 
      "isRemove"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._POPOVER_FIRST_TAB_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._POPOVER_SECOND_TAB_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildModuleData", 
    "setModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider._buildModuleData

- Kind: method
- Signature: (self, vehicleModule, isInstalledInSlot, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleModule", 
      "isInstalledInSlot", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider.setModule

- Kind: method
- Signature: (self, newId, oldId, isRemove)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newId", 
      "oldId", 
      "isRemove"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._convertTarget

- Kind: function
- Signature: (target, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "target", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._extendByModuleData

- Kind: function
- Signature: (targetData, vehicleModule, vehDescr, extenders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "targetData", 
      "vehicleModule", 
      "vehDescr", 
      "extenders"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._formatValuesString

- Kind: function
- Signature: (valuesStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "valuesStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._getInstallReason

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "module", 
      "vehicle", 
      "reason", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._getStatus

- Kind: function
- Signature: (reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select_popover.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._logger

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.fittingSelectModuleExtenders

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_select/module_extenders.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.formatModuleParamName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "paramName", 
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/formatters.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.formatParameter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "parameterName", 
      "paramValue", 
      "parameterState", 
      "colorScheme", 
      "formatSettings", 
      "allowSmartRound", 
      "showZeroDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/formatters.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.getItemPricesVOWithReason

- Kind: function
- Signature: (reason, *itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reason"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.getTypeInfoByName

- Kind: function
- Signature: (typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.str_builder

- Kind: function
- Signature: (delimiter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "delimiter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/text_styles.py", 
    "first_line": 632, 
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

- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getInitialTabIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._prepareInitialData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover._saveTabIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.setVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover — INHERITS → gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FITTING_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getAltPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getHighlightType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getOverlayType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.getTarget (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayInstall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRemove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.descriptor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.inventoryCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isForSale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInInventory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRemovable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.isUnlocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.rentInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.restoreInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.sellPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem.userType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.buyVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.listOverlayClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setAutoRearm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.setVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta.upgradeVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.FittingSelectPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_ECONOMY_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover._getSlotIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover._prepareInitialData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.ModuleFittingSelectPopover — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.CommonFittingSelectPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._PopoverLogicProvider__extendByTypeSpecificData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildCommonModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._buildModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getItemsSortingKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getSpecificCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider._getSuitableItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.getDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.setModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider.setTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getShot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installModifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.installTurret (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasBurst (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasCharge (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maxHealth (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.modifications (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.objectSlots (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.VehicleDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider._buildModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider.setModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._HangarLogicProvider — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider._buildModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider.setModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover._PreviewLogicProvider — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover.PopoverLogicProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — IMPORTS → gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select_popover — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:34:10Z | runtime_introspection | Read-only REPL inventory: 320 symbols and 312 relationships.
