# gui.impl.lobby.vehicle_compare.interactors runtime API

- Module: gui.impl.lobby.vehicle_compare.interactors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:43Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_compare.interactors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseBattleBoosterInteractor", 
    "BaseConsumableInteractor", 
    "BaseOptDeviceInteractor", 
    "BaseSetupModel", 
    "CompareBattleBoosterInteractor", 
    "CompareConsumableInteractor", 
    "CompareInteractingItem", 
    "CompareOptDeviceInteractor", 
    "Event", 
    "InteractingItem", 
    "NONE_ID", 
    "_sendSelectSlotAction", 
    "_sendSwapSlotAction", 
    "cmp_helpers"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getSetupLayout"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getSetupLayout"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "affectsTTC", 
    "getCurrentCategories", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getSetupLayout"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor"
}

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getCurrentCategories

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

### gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "changeSlotItem", 
    "revertSlot", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.changeSlotItem

- Kind: method
- Signature: (self, slotID, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "itemIntCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.revertSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.swapSlots

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "changeSlotItem", 
    "revertSlot", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.changeSlotItem

- Kind: method
- Signature: (self, slotID, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "itemIntCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.revertSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.swapSlots

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "onSelected"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "changeSlotItem", 
    "revertSlot", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.changeSlotItem

- Kind: method
- Signature: (self, slotID, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "itemIntCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.revertSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.swapSlots

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.InteractingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_InteractingItem__item", 
    "_itemsCache", 
    "clear", 
    "getItem", 
    "onAcceptComplete", 
    "onItemUpdated", 
    "onRevert", 
    "onSlotAction", 
    "setItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.InteractingItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.InteractingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.InteractingItem.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.InteractingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.InteractingItem.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.InteractingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors.NONE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.vehicle_compare.interactors._sendSelectSlotAction

- Kind: function
- Signature: (interactor, slotID, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "interactor", 
      "slotID", 
      "itemIntCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_compare.interactors._sendSwapSlotAction

- Kind: function
- Signature: (interactor, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "interactor", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 11, 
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

- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getCurrentCategories (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem — INHERITS → gui.impl.lobby.tank_setup.interactors.base.InteractingItem (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.InteractingItem — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.InteractingItem.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.InteractingItem — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.InteractingItem.getItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.InteractingItem — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.interactors.InteractingItem.setItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.InteractingItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.interactors — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:43Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 50 relationships.
