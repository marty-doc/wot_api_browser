# gui.Scaleform.daapi.view.lobby.storage.vehicle_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.vehicle_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:05Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "InventoryCategoryView", 
    "VehicleView", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_buildItems", 
    "_dispose", 
    "_getInvVehicleCriteria", 
    "_getItemList", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getItemTypeIDs", 
    "_getRequestCriteria", 
    "_getVO", 
    "_getVoList", 
    "_inventoryUpdatesCallback", 
    "_populate", 
    "_update", 
    "containItemType", 
    "scrolledToBottom"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._buildItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getInvVehicleCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getItemList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getItemSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getItemTypeIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getRequestCriteria

- Kind: method
- Signature: (self, invVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invVehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getVoList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._inventoryUpdatesCallback

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView.containItemType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView.scrolledToBottom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/category_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildItems", 
    "_dispose", 
    "_getItemTypeID", 
    "_getVO", 
    "_onCacheResync", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._buildItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/vehicle_view.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/vehicle_view.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/vehicle_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._getVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/vehicle_view.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._onCacheResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/vehicle_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/storage/vehicle_view.py", 
    "first_line": 9, 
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

- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getInvVehicleCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getItemList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getItemTypeIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._inventoryUpdatesCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView.containItemType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.InventoryCategoryView — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:05Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
