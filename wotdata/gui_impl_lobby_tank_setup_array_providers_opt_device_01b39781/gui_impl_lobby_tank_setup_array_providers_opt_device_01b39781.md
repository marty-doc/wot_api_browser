# gui.impl.lobby.tank_setup.array_providers.opt_device runtime API

- Module: gui.impl.lobby.tank_setup.array_providers.opt_device
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:28Z
- Symbols: 264
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.array_providers.opt_device

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ArrayOptDeviceProvider", 
    "BaseArrayProvider", 
    "BaseOptDeviceProvider", 
    "BonusModel", 
    "BonusValueModel", 
    "DeconstructItemModel", 
    "DeconstructOptDeviceOnVehicleProvider", 
    "DeconstructOptDeviceStorageProvider", 
    "DeluxeOptDeviceProvider", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "ItemHighlightTypes", 
    "ListTypes", 
    "ModernisedOptDeviceProvider", 
    "OptDeviceSlotModel", 
    "R", 
    "REQ_CRITERIA", 
    "SimpleOptDeviceProvider", 
    "SlotCategories", 
    "SpecializationModel", 
    "TrophyOptDeviceProvider", 
    "VehicleBaseArrayProvider", 
    "ZERO_MONEY", 
    "_getInstalledSet", 
    "_getModernizedInstalledList", 
    "_logger", 
    "backport", 
    "chain", 
    "dependency", 
    "fillVehicleInfo", 
    "first", 
    "getCategoriesMask", 
    "izip", 
    "logging", 
    "partial", 
    "typing"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillBonuses", 
    "_fillEffects", 
    "_fillVehicle", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillBonuses

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillEffects

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillVehicle

- Kind: method
- Signature: (self, model, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseArrayProvider__items", 
    "_getCriteria", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_itemsCache", 
    "_sortItems", 
    "createArray", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "getItems", 
    "getItemsList", 
    "hasUnfitItems", 
    "updateArray", 
    "updateItems", 
    "updateSlot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._sortItems

- Kind: method
- Signature: (self, items, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.createArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemFilter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.fillArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "array", 
      "ctx", 
      "itemFilter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.hasUnfitItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateArray

- Kind: method
- Signature: (self, array, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "array", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BaseOptDeviceProvider__getAppropriateCategories", 
    "_fillBonuses", 
    "_fillEffects", 
    "_fillSpecializations", 
    "_fillWotPlusStatus", 
    "_getEquipment", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_wotPlusController", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._BaseOptDeviceProvider__getAppropriateCategories

- Kind: method
- Signature: (self, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillBonuses

- Kind: method
- Signature: (self, model, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillEffects

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillSpecializations

- Kind: method
- Signature: (self, model, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillWotPlusStatus

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getItemTypeID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getLocaleName", 
    "getValues", 
    "getValuesType", 
    "setLocaleName", 
    "setValues"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getLocaleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getValuesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.setLocaleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.setValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MUL_VALUE", 
    "_initialize", 
    "getIsDebuff", 
    "getValue", 
    "getValueKey", 
    "getValueType", 
    "setIsDebuff", 
    "setValue", 
    "setValueKey", 
    "setValueType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getIsDebuff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValueKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setIsDebuff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValueKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValueType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/bonus_value_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "bonuses", 
    "getBonusesType", 
    "getDeviceID", 
    "getDeviceImage", 
    "getDeviceLevel", 
    "getDeviceName", 
    "getEffect", 
    "getEquipCoinsForDeconstruction", 
    "getSelectedCount", 
    "getStorageCount", 
    "getVehicleInfoType", 
    "setDeviceID", 
    "setDeviceImage", 
    "setDeviceLevel", 
    "setDeviceName", 
    "setEffect", 
    "setEquipCoinsForDeconstruction", 
    "setSelectedCount", 
    "setStorageCount", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getEquipCoinsForDeconstruction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getSelectedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getStorageCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setEffect

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setEquipCoinsForDeconstruction

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setSelectedCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setStorageCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/deconstruct_item_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_fillSelectedCount", 
    "_getItemSortKey", 
    "getFilterFunc", 
    "getItemViewModel", 
    "getItemsList", 
    "getTotalPrice", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider._fillSelectedCount

- Kind: method
- Signature: (self, model, itemPair, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "itemPair", 
      "ctx"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getFilterFunc

- Kind: method
- Signature: (self, upgradedPair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "upgradedPair"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getTotalPrice

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.updateSlot

- Kind: method
- Signature: (self, model, itemPair, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "itemPair", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_fillSelectedCount", 
    "_fillStorageCount", 
    "_getCriteria", 
    "getFilterFunc", 
    "getItemViewModel", 
    "getLimit", 
    "getTotalPrice", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._fillSelectedCount

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._fillStorageCount

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getFilterFunc

- Kind: method
- Signature: (self, upgradedPair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "upgradedPair"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getLimit

- Kind: method
- Signature: (self, item, upgradedPair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "upgradedPair"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getTotalPrice

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_lobbyCtx", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._fillHighlight

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.GUI_ITEM_TYPE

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

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache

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

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/item_highlight_types.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ListTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ON_VEHICLE", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_sortItems", 
    "createSlot", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._fillHighlight

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._sortItems

- Kind: method
- Signature: (self, items, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "bonuses", 
    "getActiveSpecsMask", 
    "getBonusesType", 
    "getDestroyTooltipBodyPath", 
    "getEffect", 
    "getIsModernized", 
    "getIsTrophy", 
    "getIsUpgradable", 
    "getLevel", 
    "getSpecializationsType", 
    "getWithDescription", 
    "setActiveSpecsMask", 
    "setDestroyTooltipBodyPath", 
    "setEffect", 
    "setIsModernized", 
    "setIsTrophy", 
    "setIsUpgradable", 
    "setLevel", 
    "setWithDescription", 
    "specializations"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getActiveSpecsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getDestroyTooltipBodyPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsModernized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsUpgradable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getSpecializationsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getWithDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setActiveSpecsMask

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setDestroyTooltipBodyPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setEffect

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsModernized

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsUpgradable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setWithDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/opt_device_slot_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.specializations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA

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

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.SlotCategories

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

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EMPTY", 
    "_initialize", 
    "getIsClickable", 
    "getIsCorrect", 
    "getName", 
    "setIsClickable", 
    "setIsCorrect", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getIsClickable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getIsCorrect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setIsClickable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setIsCorrect

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/specialization_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_isInstallAllowed", 
    "_sortItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._fillHighlight

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._isInstallAllowed

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._sortItems

- Kind: method
- Signature: (self, items, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/opt_device.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleBaseArrayProvider__hasUnfitItems", 
    "_fillBuyPrice", 
    "_fillBuyStatus", 
    "_fillStatus", 
    "_getCriteria", 
    "_getCurrentLayout", 
    "_getInstalledLayout", 
    "_getItemCriteria", 
    "_getSetupLayout", 
    "_getVehicle", 
    "_interactor", 
    "_isInstallAllowed", 
    "_mayInstall", 
    "createSlot", 
    "getItemsList", 
    "getUnfilteredItemsList", 
    "hasUnfitItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillBuyPrice

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillBuyStatus

- Kind: method
- Signature: (self, model, item, isInstalledOrMounted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "isInstalledOrMounted"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillStatus

- Kind: method
- Signature: (self, model, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._isInstallAllowed

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.getItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.getUnfilteredItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.hasUnfitItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/base.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device._getInstalledSet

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device._getModernizedInstalledList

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device._logger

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

### gui.impl.lobby.tank_setup.array_providers.opt_device.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.fillVehicleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehInfo", 
      "vehicle", 
      "separateIGRTag", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/vehicle_helper.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.first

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

### gui.impl.lobby.tank_setup.array_providers.opt_device.getCategoriesMask

- Kind: function
- Signature: (categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "categories"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.opt_device.izip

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

### gui.impl.lobby.tank_setup.array_providers.opt_device.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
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

- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillEffects (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._fillVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.createArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.fillArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseArrayProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._BaseOptDeviceProvider__getAppropriateCategories (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillEffects (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillSpecializations (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._fillWotPlusStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getEquipment (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getLocaleName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getValues (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.setLocaleName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel.setValues (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getIsDebuff (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValueKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.getValueType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setIsDebuff (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValueKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel.setValueType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.BonusValueModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceImage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getDeviceName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getEffect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getEquipCoinsForDeconstruction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getSelectedCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getStorageCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceImage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setDeviceName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setEffect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setEquipCoinsForDeconstruction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setSelectedCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.setStorageCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider._fillSelectedCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getFilterFunc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceOnVehicleProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._fillSelectedCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._fillStorageCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getFilterFunc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getLimit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeconstructOptDeviceStorageProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.ArrayOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ListTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.ModernisedOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getActiveSpecsMask (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getDestroyTooltipBodyPath (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getEffect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsModernized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsTrophy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getIsUpgradable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getSpecializationsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.getWithDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setActiveSpecsMask (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setDestroyTooltipBodyPath (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setEffect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsModernized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsTrophy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setIsUpgradable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.setWithDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel.specializations (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.opt_device.OptDeviceSlotModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SimpleOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getIsClickable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getIsCorrect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setIsClickable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setIsCorrect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel.setName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.SpecializationModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.TrophyOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillBuyPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillBuyStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.getUnfilteredItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.opt_device.VehicleBaseArrayProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.izip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.opt_device — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.array_providers.opt_device — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.array_providers.opt_device — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.array_providers.opt_device — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.array_providers.opt_device — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:28Z | runtime_introspection | Read-only REPL inventory: 264 symbols and 262 relationships.
