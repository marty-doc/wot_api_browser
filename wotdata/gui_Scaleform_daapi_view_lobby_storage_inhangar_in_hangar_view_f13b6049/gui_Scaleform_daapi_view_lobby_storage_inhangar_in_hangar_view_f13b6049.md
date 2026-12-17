# gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:34:37Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "STORAGE", 
    "STORAGE_CONSTANTS", 
    "StorageCategoryInHangarDataVO", 
    "StorageCategoryInHangarView", 
    "StorageCategoryInHangarViewMeta", 
    "StorageVehicleFilterPopover", 
    "VehiclesFilterPopover", 
    "_RENT_TAB_DATA", 
    "_SEARCH_INPUT_MAX_CHARS", 
    "_TABS_DATA", 
    "absolute_import", 
    "dependency", 
    "namedtuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.STORAGE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 121, 
  "attribute_names": [
    "BLUEPRINTS_BUTTONLABEL_GOTOBLUEPRINTS", 
    "BLUEPRINTS_CARD_ADDITIONAL", 
    "BLUEPRINTS_CARD_CONVERTAVAILABLE", 
    "BLUEPRINTS_CARD_CONVERTREQUIRED", 
    "BLUEPRINTS_CARD_PLUS", 
    "BLUEPRINTS_CAROUSEL_TITLE", 
    "BLUEPRINTS_CHECKBOX_LABEL", 
    "BLUEPRINTS_NATIONBAR_TITLE", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_BODY", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_HEADER", 
    "BLUEPRINTS_NOITEMS_FILL_BODY", 
    "BLUEPRINTS_NOITEMS_FILL_HEADER", 
    "BLUEPRINTS_NOITEMS_RECEIVE_BODY", 
    "BLUEPRINTS_NOITEMS_RECEIVE_HEADER", 
    "BLUEPRINTS_TITLE", 
    "BUTTONDECONSTRUCT_TOOLTIP_BODY", 
    "BUTTONDECONSTRUCT_TOOLTIP_HEADER", 
    "BUTTONLABEL_ACTIVATE", 
    "BUTTONLABEL_PREVIEW", 
    "BUTTONLABEL_REMOVE", 
    "BUTTONLABEL_RESTORE", 
    "BUTTONLABEL_SELECT", 
    "BUTTONLABEL_SELL", 
    "BUTTONSELL_TOOLTIP_BODY", 
    "BUTTONSELL_TOOLTIP_HEADER", 
    "BUTTONUPGRADE_TOOLTIP_BODY", 
    "CARD_ATTACHMENT_HOVER_PARTOFBUNDLE_LABEL", 
    "CARD_CANNOTSELLTITLE", 
    "CARD_VEHICLE_HOVER_MAXADDITIONALPRICELABEL", 
    "CARD_VEHICLE_HOVER_RESTOREAVAILABLELABEL", 
    "CARD_VEHICLE_TRADEOFFPRICELABEL", 
    "CREWBOOKS_FILTERS_NATION", 
    "CREWBOOKS_FILTERS_NATION_ALL", 
    "CREWBOOKS_FILTERS_TITLE", 
    "CREWBOOKS_NOITEMS_INFO", 
    "CUSTOMIZATIONSUITABLEFORALL_LABEL", 
    "CUSTOMIZATIONSUITABLE_LABEL", 
    "CUSTOMIZATION_NOITEMS_NAVIGATIONBUTTON", 
    "CUSTOMIZATION_NOITEMS_TITLE", 
    "CUSTOMIZATION_SECTIONTITLE", 
    "DEVICES_FILTERS_ALL", 
    "DEVICES_FILTERS_DELUXE", 
    "DEVICES_FILTERS_MODERNIZED", 
    "DEVICES_FILTERS_SIMPLE", 
    "DEVICES_FILTERS_TROPHY", 
    "EQUIPMENT_COOLDOWN", 
    "EQUIPMENT_EXTENDEDDESCRIPTION", 
    "FILTER_NORESULTSBTN_LABEL", 
    "FILTER_SOMETIERSONLYMESSAGE", 
    "FILTER_WARNINGMESSAGE", 
    "FORSELL_NOITEMS_TITLE", 
    "FORSELL_SECTIONTITLE", 
    "INHANGAR_FILTERTITLE", 
    "INHANGAR_NOIMAGE", 
    "INHANGAR_NOITEMS_ALLTAB_TITLE", 
    "INHANGAR_NOITEMS_RENTTAB_TITLE", 
    "INHANGAR_NOITEMS_RESTORETAB_TITLE", 
    "INHANGAR_SECTIONTITLE", 
    "INHANGAR_TABS_ALL", 
    "INHANGAR_TABS_RENT", 
    "INHANGAR_TABS_RESTORE", 
    "INVENTORY_FILTERTYPE_CONSUMABLES", 
    "INVENTORY_FILTERTYPE_INSTRUCTIONS", 
    "INVENTORY_FILTERTYPE_OTHER", 
    "MARKEVERYTHING", 
    "MODULECOMPATIBLE_LABEL", 
    "MODULECOMPATIBLE_MOREVEHICLES", 
    "NOTAVAILABLE_NAVIGATIONBUTTON", 
    "NOTAVAILABLE_TITLE", 
    "OFFERS_EXPIRATION", 
    "OFFERS_GIFTAMOUNT", 
    "OFFERS_GIFTSTITLE", 
    "OFFERS_NOITEMS_TITLE", 
    "OFFERS_SECTIONTITLE", 
    "OPTDEVICE_HOVER_EFFECT", 
    "PERSONALRESERVES_ACTIVECOUNTLABEL", 
    "PERSONALRESERVES_CARD_ACTIVATED", 
    "PERSONALRESERVES_CARD_NOTAVAILABLE", 
    "PERSONALRESERVES_DURATIONFILTER_BTN_LABEL", 
    "PERSONALRESERVES_DURATIONFILTER_LABEL", 
    "PERSONALRESERVES_FILTERTITLE", 
    "PERSONALRESERVES_NAVIGATETOSHOPLABEL", 
    "PERSONALRESERVES_NOITEMS_TITLE", 
    "PERSONALRESERVES_SECTIONTITLE", 
    "PERSONALRESERVES_TYPEFILTER_LABEL", 
    "RESTORETIMELEFT_TIMELESS", 
    "SHELLCOMPATIBLE_LABEL", 
    "SHELLCOMPATIBLE_MOREGUNS", 
    "STORAGE_BALANCELABEL", 
    "STORAGE_FILTERTITLE", 
    "STORAGE_NOITEMS_NAVIGATIONBUTTON", 
    "STORAGE_NOITEMS_TITLE", 
    "STORAGE_NOITEMS_TITLESHORT", 
    "STORAGE_SECTIONTITLE", 
    "STORAGE_TABS_ALL", 
    "STORAGE_TABS_CONSUMABLE", 
    "STORAGE_TABS_CREWBOOKS", 
    "STORAGE_TABS_DEVICES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_EQUIPMENT", 
    "STORAGE_TABS_MODULES", 
    "STORAGE_TABS_MODULES_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_MODULES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_SHELLS", 
    "STORAGE_TABS_SHELLS_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_SHELLS_FILTER_TYPE_LABEL", 
    "STORAGE_VEHICLESELECTPOPOVER_LABEL", 
    "STYLEPREVIEW_TOOLTIP", 
    "VEHICLESELECTPOPOVER_NOVEHICLES", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "VEHICLESELECTPOPOVER_VEHICLENAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.STORAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

StorageCategoryInHangarDataVO(displayString, isZeroCount, shouldShow, searchInputLabel, searchInputName, searchInputTooltip, searchInputMaxChars)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "displayString", 
    "isZeroCount", 
    "searchInputLabel", 
    "searchInputMaxChars", 
    "searchInputName", 
    "searchInputTooltip", 
    "shouldShow"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StorageCategoryInHangarDataVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StorageCategoryInHangarDataVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.displayString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.isZeroCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputMaxChars

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.shouldShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StorageCategoryInHangarView__canShowRentTab", 
    "_itemsCache", 
    "_populate", 
    "getTabsData", 
    "setActiveState", 
    "setActiveTab"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StorageCategoryInHangarViewMeta.StorageCategoryInHangarViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView._StorageCategoryInHangarView__canShowRentTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/in_hangar_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/in_hangar_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.getTabsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/in_hangar_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/in_hangar_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.setActiveTab

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/in_hangar_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setTabsDataS", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta.as_setTabsDataS

- Kind: method
- Signature: (self, tabs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryInHangarViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StorageCategoryInHangarViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getInitialVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover._getInitialVO

- Kind: method
- Signature: (self, filters, xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filters", 
      "xpRateMultiplier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/in_hangar_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehiclesFilterPopover__getRoleVO", 
    "_VehiclesFilterPopover__getRolesLabel", 
    "_VehiclesFilterPopover__getSeenEnties", 
    "_VehiclesFilterPopover__getSelectedVehType", 
    "_VehiclesFilterPopover__markAsSeen", 
    "_VehiclesFilterPopover__onCarouselSwitched", 
    "_dispose", 
    "_generateMapping", 
    "_getInitialVO", 
    "_getUpdateVO", 
    "_packSpecial", 
    "_update", 
    "changeFilter", 
    "changeSearchNameVehicle", 
    "itemsCache", 
    "setTankCarousel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getRoleVO

- Kind: method
- Signature: (role, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "role", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getRolesLabel

- Kind: method
- Signature: (vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getSeenEnties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getSelectedVehType

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__markAsSeen

- Kind: method
- Signature: (self, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entry"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__onCarouselSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._generateMapping

- Kind: method
- Signature: (cls, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "hasRented", 
      "hasEvent", 
      "hasRoles", 
      "hasCustomization"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._getInitialVO

- Kind: method
- Signature: (self, filters, xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filters", 
      "xpRateMultiplier"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._getUpdateVO

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._packSpecial

- Kind: method
- Signature: (self, entry, filterCtx, isSelected, tooltipRes, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "entry", 
      "filterCtx", 
      "isSelected", 
      "tooltipRes", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInitial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.changeFilter

- Kind: method
- Signature: (self, sectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.changeSearchNameVehicle

- Kind: method
- Signature: (self, inputText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inputText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.setTankCarousel

- Kind: method
- Signature: (self, carousel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "carousel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_popover.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view._SEARCH_INPUT_MAX_CHARS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.STORAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.STORAGE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.displayString (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.isZeroCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputMaxChars (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputTooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.shouldShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta.as_setTabsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView._StorageCategoryInHangarView__canShowRentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.getTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.setActiveTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView — INHERITS → gui.Scaleform.daapi.view.meta.StorageCategoryInHangarViewMeta.StorageCategoryInHangarViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover — INHERITS → gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getRoleVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getRolesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getSeenEnties (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getSelectedVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__markAsSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__onCarouselSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._getUpdateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._packSpecial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.setTankCarousel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover — INHERITS → gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:34:37Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 58 relationships.
