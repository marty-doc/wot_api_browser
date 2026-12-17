# gui.impl.lobby.easy_tank_equip.cards.consumables_card runtime API

- Module: gui.impl.lobby.easy_tank_equip.cards.consumables_card
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:43Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.cards.consumables_card

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseCard", 
    "BasePreset", 
    "ConsumablesCard", 
    "ConsumablesPreset", 
    "ConsumablesPresetModel", 
    "ConsumablesPresetSlotModel", 
    "ItemHighlightTypes", 
    "typing"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BaseCard__fillPresetsModels", 
    "_BaseCard__fillProposalModel", 
    "_getEvents", 
    "_getPreset", 
    "_onPresetsUpdated", 
    "_onPricesUpdated", 
    "_onSelect", 
    "_onSwitchPreset", 
    "finalize", 
    "initialize", 
    "updateModel", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._BaseCard__fillPresetsModels

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._BaseCard__fillProposalModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._onPresetsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._onPricesUpdated

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._onSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._onSwitchPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fillPresetModel", 
    "fillSlotInfoModel", 
    "getPresetModel", 
    "updatePresetModelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset.fillPresetModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "presetInfo", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset.fillSlotInfoModel

- Kind: method
- Signature: (cls, model, slotInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "slotInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset.getPresetModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset.updatePresetModelPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "presetInfo", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/consumables_card.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ConsumablesPreset__fillPresetItemsModels", 
    "_ConsumablesPreset__fillPresetSlotModel", 
    "fillPresetModel", 
    "getPresetModel"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset._ConsumablesPreset__fillPresetItemsModels

- Kind: method
- Signature: (cls, model, presetInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "presetInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/consumables_card.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset._ConsumablesPreset__fillPresetSlotModel

- Kind: method
- Signature: (cls, model, presetSlotInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "presetSlotInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/consumables_card.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset.fillPresetModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "presetInfo", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/consumables_card.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset.getPresetModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/consumables_card.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getType", 
    "setItems", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/consumables_preset_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/consumables_preset_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/consumables_preset_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/consumables_preset_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/consumables_preset_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/consumables_preset_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getInfoType", 
    "info"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/consumables_preset_slot_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel.getInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/consumables_preset_slot_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel.info

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel"
}

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ItemHighlightTypes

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

### gui.impl.lobby.easy_tank_equip.cards.consumables_card.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.consumables_card.ItemHighlightTypes", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BaseCard — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset.fillSlotInfoModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset.updatePresetModelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.BasePreset — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesCard — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.getItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.getType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.setItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel.setType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetModel — INHERITS → gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel.getInfoType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel.info (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPresetSlotModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset._ConsumablesPreset__fillPresetItemsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset._ConsumablesPreset__fillPresetSlotModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ConsumablesPreset — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ItemHighlightTypes — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.consumables_card.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.consumables_card — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:43Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 39 relationships.
