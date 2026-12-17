# gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:34:36Z
- Symbols: 107
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AllVehiclesTabView", 
    "AllVehiclesTabViewMeta", 
    "CACHE_SYNC_REASON", 
    "CriteriesGroup", 
    "GUI_ITEM_TYPE", 
    "IIGRController", 
    "REQ_CRITERIA", 
    "STORAGE", 
    "StorageCarouselDataProvider", 
    "StorageCarouselEnvironment", 
    "StorageCarouselFilter", 
    "TOOLTIPS", 
    "VIEW_ALIAS", 
    "_AllVehiclesTabCriteriesGroup", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "getBuyVehiclesUrl", 
    "shared_events", 
    "showShop"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AllVehiclesTabView__onVehicleBecomeElite", 
    "_AllVehiclesTabView__onVehicleClientStateChanged", 
    "_AllVehiclesTabView__onViewLoaded", 
    "_AllVehiclesTabView__updateFilterWarning", 
    "_AllVehiclesTabView__updateIgrType", 
    "_AllVehiclesTabView__updateVehicles", 
    "_createDataProvider", 
    "_dispose", 
    "_igrCtrl", 
    "_onCacheResync", 
    "_populate", 
    "applyFilter", 
    "navigateToStore", 
    "sellItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta", 
    "gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__onVehicleBecomeElite

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__onVehicleClientStateChanged

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__updateFilterWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__updateIgrType

- Kind: method
- Signature: (self, roomType, xpFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roomType", 
      "xpFactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicles", 
      "filterCriteria", 
      "forceFilter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView.applyFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView.navigateToStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView.sellItem

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "navigateToStore", 
    "sellItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta.navigateToStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AllVehiclesTabViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta.sellItem

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AllVehiclesTabViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CACHE_SYNC_REASON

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "apply", 
    "criteria", 
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup.apply

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.STORAGE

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider._getVehicleStats

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "applyFilter", 
    "blinkCounter", 
    "changeSearchNameVehicle", 
    "clear", 
    "filter", 
    "formatCountVehicles", 
    "resetFilter", 
    "setDataProvider", 
    "showItemInfo", 
    "updateCounter", 
    "updateSearchInput"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.Scaleform.daapi.view.meta.StorageCarouselEnvironmentMeta.StorageCarouselEnvironmentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.applyFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.blinkCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.changeSearchNameVehicle

- Kind: method
- Signature: (self, inputText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inputText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.formatCountVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.resetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.setDataProvider

- Kind: method
- Signature: (self, dp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.showItemInfo

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.updateCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.updateSearchInput

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_carousel_environment.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselFilter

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselFilter", 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4802, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rentType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "part"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/all_vehicles_tab.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.g_playerEvents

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.getBuyVehiclesUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.showShop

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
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

- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__onVehicleBecomeElite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__onVehicleClientStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__updateFilterWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__updateIgrType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._AllVehiclesTabView__updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — INHERITS → gui.Scaleform.daapi.view.lobby.storage.storage_carousel_environment.StorageCarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.AllVehiclesTabView — INHERITS → gui.Scaleform.daapi.view.meta.AllVehiclesTabViewMeta.AllVehiclesTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup.criteria (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.CriteriesGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController.getRoomType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController.getXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.STORAGE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.blinkCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.formatCountVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.setDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.showItemInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.updateCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.updateSearchInput (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.ICarouselEnvironment (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — INHERITS → gui.Scaleform.daapi.view.meta.StorageCarouselEnvironmentMeta.StorageCarouselEnvironmentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselEnvironment — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.StorageCarouselFilter — INHERITS → gui.filters.carousel_filter.SessionCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab._AllVehiclesTabCriteriesGroup — INHERITS → gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:34:36Z | runtime_introspection | Read-only REPL inventory: 107 symbols and 109 relationships.
