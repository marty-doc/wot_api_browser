# gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:34:43Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "DialogsInterface", 
    "GUI_ITEM_TYPE", 
    "IRestoreController", 
    "ItemPrice", 
    "R", 
    "REQ_CRITERIA", 
    "RestoreExchangeCreditsMeta", 
    "RestoreVehiclesTabView", 
    "RestoreVehiclesTabViewMeta", 
    "StorageCarouselDataProvider", 
    "StorageCarouselFilter", 
    "_RestoreStorageCarouselFilter", 
    "_RestoreVehiclesDataProvider", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "enoughCreditsForRestore", 
    "getItemPricesVO", 
    "getVehicleRestoreInfo", 
    "shared_events"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankmenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSubmitterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta._getSubmitterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RestoreVehiclesTabView__updateVehicles", 
    "_createDataProvider", 
    "_dispose", 
    "_onCacheResync", 
    "_populate", 
    "_restoreCtrl", 
    "restoreItem", 
    "showItemInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._RestoreVehiclesTabView__updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicles", 
      "filterCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView.restoreItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView.showItemInfo

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "restoreItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta.restoreItem

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RestoreVehiclesTabViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildVehicle", 
    "_getVehicleStats", 
    "_setBaseCriteria", 
    "_vehicleComparisonKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/__init__.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._getVehicleStats

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/__init__.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "load"
  ], 
  "bases": [
    "gui.filters.carousel_filter.SessionCarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/__init__.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "save"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_addCriteria", 
    "_buildVehicle", 
    "applyFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider._addCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider.applyFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceApply"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.adisp_process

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.enoughCreditsForRestore

- Kind: function
- Signature: (restoreCreditsPrice, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "restoreCreditsPrice", 
      "itemsCache"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_helpers.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.getItemPricesVO

- Kind: function
- Signature: (*itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/__init__.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.getVehicleRestoreInfo

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_helpers.py", 
    "first_line": 347, 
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

- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.defPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta.restoreItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._RestoreVehiclesTabView__updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView.restoreItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView.showItemInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView — INHERITS → gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter — INHERITS → gui.filters.carousel_filter.SessionCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter.save (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter — INHERITS → gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider._addCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:34:43Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 53 relationships.
