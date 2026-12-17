# gui.impl.lobby.tank_setup.interactors.battle_booster runtime API

- Module: gui.impl.lobby.tank_setup.interactors.battle_booster
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:42Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.interactors.battle_booster

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsFactory", 
    "BaseAutoRenewal", 
    "BaseBattleBoosterInteractor", 
    "BaseEquipmentInteractor", 
    "BaseSetupModel", 
    "BattleBoosterAutoRenewal", 
    "BattleBoosterInteractor", 
    "TankSetupConstants", 
    "VehicleAutoBattleBoosterEquipProcessor", 
    "adisp_process", 
    "await_callback", 
    "decorators", 
    "shop", 
    "typing", 
    "wg_async"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_value", 
    "_vehicle", 
    "changeValue", 
    "getLocalValue", 
    "getValue", 
    "processVehicleAutoRenewal", 
    "setLocalValue", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.changeValue

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.getLocalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.setLocalValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor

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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_installedIndices", 
    "_playerLayout", 
    "_resetInstalledIndices", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "buyMore", 
    "changeSlotItem", 
    "getPlayerLayout", 
    "revertSlot", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor._resetInstalledIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base_equipment.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor._resetPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base_equipment.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base_equipment.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.changeSlotItem

- Kind: method
- Signature: (self, slotID, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "itemIntCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base_equipment.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base_equipment.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.revertSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base_equipment.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base_equipment.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID", 
      "actionType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "swap"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base_equipment.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel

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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getValue", 
    "processVehicleAutoRenewal"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor", 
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

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "onlyInstalled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.VehicleAutoBattleBoosterEquipProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.adisp_process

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

### gui.impl.lobby.tank_setup.interactors.battle_booster.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.wg_async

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.changeValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor._resetInstalledIndices (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.VehicleAutoBattleBoosterEquipProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.battle_booster — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.battle_booster — IMPORTS → gui.shop (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.battle_booster — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:42Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 54 relationships.
