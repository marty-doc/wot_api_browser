# gui.impl.lobby.tank_setup.array_providers.battle_booster runtime API

- Module: gui.impl.lobby.tank_setup.array_providers.battle_booster
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:27Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.array_providers.battle_booster

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseBattleBoosterProvider", 
    "BaseSlotModel", 
    "BattleBoosterSlotModel", 
    "CrewBattleBoosterProvider", 
    "GUI_ITEM_TYPE", 
    "ItemHighlightTypes", 
    "OptDeviceBattleBoosterProvider", 
    "REQ_CRITERIA", 
    "VehicleBaseArrayProvider", 
    "formatValueToColorTag", 
    "g_currentVehicle"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillDescription", 
    "_fillHighlights", 
    "_fillStatus", 
    "_getEquipment", 
    "_getInstaledBoosterSet", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillDescription

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillHighlights

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillStatus

- Kind: method
- Signature: (self, model, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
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
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getInstaledBoosterSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getItemTypeID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider", 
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
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_initialize", 
    "getHighlightType", 
    "getImageName", 
    "getInstalledSlotId", 
    "getIntCD", 
    "getIsDisabled", 
    "getIsFreeToDemount", 
    "getIsLocked", 
    "getIsMounted", 
    "getIsMountedInOtherSetup", 
    "getIsMountedMoreThanOne", 
    "getIsVisible", 
    "getItemInstalledSetupIdx", 
    "getItemInstalledSetupSlotIdx", 
    "getItemTypeID", 
    "getItemsInStorage", 
    "getItemsInVehicle", 
    "getLockReason", 
    "getName", 
    "getOverlayType", 
    "getPriceType", 
    "getSpecializationsType", 
    "price", 
    "setHighlightType", 
    "setImageName", 
    "setInstalledSlotId", 
    "setIntCD", 
    "setIsDisabled", 
    "setIsFreeToDemount", 
    "setIsLocked", 
    "setIsMounted", 
    "setIsMountedInOtherSetup", 
    "setIsMountedMoreThanOne", 
    "setIsVisible", 
    "setItemInstalledSetupIdx", 
    "setItemInstalledSetupSlotIdx", 
    "setItemTypeID", 
    "setItemsInStorage", 
    "setItemsInVehicle", 
    "setLockReason", 
    "setName", 
    "setOverlayType", 
    "specializations"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getHighlightType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getImageName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getInstalledSlotId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsFreeToDemount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMountedInOtherSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMountedMoreThanOne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemInstalledSetupIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemInstalledSetupSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemsInStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemsInVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getLockReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getSpecializationsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setHighlightType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setImageName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setInstalledSlotId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsFreeToDemount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMounted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMountedInOtherSetup

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMountedMoreThanOne

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemInstalledSetupIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemInstalledSetupSlotIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemTypeID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemsInStorage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemsInVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setLockReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_slot_model.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.specializations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getIsBuyMoreDisabled", 
    "getIsBuyMoreVisible", 
    "setDescription", 
    "setIsBuyMoreDisabled", 
    "setIsBuyMoreVisible"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/battle_booster_slot_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/battle_booster_slot_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getIsBuyMoreDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/battle_booster_slot_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getIsBuyMoreVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/battle_booster_slot_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/battle_booster_slot_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setIsBuyMoreDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/battle_booster_slot_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setIsBuyMoreVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/battle_booster_slot_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_fillDescription", 
    "_fillHighlights", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._fillDescription

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._fillHighlights

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.GUI_ITEM_TYPE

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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes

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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_fillDescription", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider._fillDescription

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA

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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider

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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillBuyPrice

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillBuyStatus

- Kind: method
- Signature: (self, model, item, isInstalledOrMounted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillStatus

- Kind: method
- Signature: (self, model, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._isInstallAllowed

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.getItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.getUnfilteredItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.hasUnfitItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider", 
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

### gui.impl.lobby.tank_setup.array_providers.battle_booster.formatValueToColorTag

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.g_currentVehicle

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getEquipment (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getInstaledBoosterSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getHighlightType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getImageName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getInstalledSlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMounted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMountedInOtherSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemInstalledSetupSlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemsInStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemsInVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getLockReason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getSpecializationsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setHighlightType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setImageName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setInstalledSlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMounted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMountedInOtherSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemInstalledSetupSlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemsInStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemsInVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setLockReason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.price (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.specializations (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getIsBuyMoreDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getIsBuyMoreVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setIsBuyMoreDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setIsBuyMoreVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillBuyPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillBuyStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.getUnfilteredItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:27Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 99 relationships.
