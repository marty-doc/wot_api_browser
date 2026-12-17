# gui.impl.lobby.easy_tank_equip.cards.opt_devices_card runtime API

- Module: gui.impl.lobby.easy_tank_equip.cards.opt_devices_card
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:44Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseCard", 
    "BasePreset", 
    "ItemHighlightTypes", 
    "OptDevicesCard", 
    "OptDevicesPreset", 
    "OptDevicesPresetModel", 
    "OptDevicesPresetSlotModel", 
    "R", 
    "SpecializationModel", 
    "TYPE_CHECKING", 
    "getCategoriesMask"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard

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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._BaseCard__fillPresetsModels

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._BaseCard__fillProposalModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onPresetsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onPricesUpdated

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onSwitchPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset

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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.fillPresetModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.fillSlotInfoModel

- Kind: method
- Signature: (cls, model, slotInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.getPresetModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.updatePresetModelPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes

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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard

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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/opt_devices_card.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OptDevicesPreset__fillPresetItemsModels", 
    "_OptDevicesPreset__fillPresetSlotModel", 
    "_OptDevicesPreset__updateOverlayAspects", 
    "_OptDevicesPreset__updateSpecializations", 
    "fillPresetModel", 
    "getPresetModel"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__fillPresetItemsModels

- Kind: method
- Signature: (cls, model, presetInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "presetInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/opt_devices_card.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__fillPresetSlotModel

- Kind: method
- Signature: (cls, model, presetSlotInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "presetSlotInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/opt_devices_card.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__updateOverlayAspects

- Kind: method
- Signature: (cls, model, presetSlotOptDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "presetSlotOptDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/opt_devices_card.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__updateSpecializations

- Kind: method
- Signature: (cls, model, presetSlotOptDevice, slotData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "presetSlotOptDevice", 
      "slotData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/opt_devices_card.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset.fillPresetModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset", 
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
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/opt_devices_card.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset.getPresetModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/opt_devices_card.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getDemountKitsCount", 
    "getItems", 
    "getItemsType", 
    "getType", 
    "setDemountKitsCount", 
    "setItems", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getDemountKitsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setDemountKitsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel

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
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.opt_device_ammunition_slot.OptDeviceAmmunitionSlot"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_slot_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel.getInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_slot_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel.info

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel"
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel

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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getIsClickable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getIsCorrect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setIsClickable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setIsCorrect

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel", 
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

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.getCategoriesMask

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BaseCard — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.fillSlotInfoModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset.updatePresetModelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.BasePreset — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesCard — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getDemountKitsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.getType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setDemountKitsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel.setType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetModel — INHERITS → gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel.getInfoType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel.info (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPresetSlotModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.opt_device_ammunition_slot.OptDeviceAmmunitionSlot (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__fillPresetItemsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__fillPresetSlotModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__updateOverlayAspects (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset._OptDevicesPreset__updateSpecializations (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.OptDevicesPreset — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getIsClickable (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getIsCorrect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.getName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setIsClickable (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setIsCorrect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel.setName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.opt_devices_card.SpecializationModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:44Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 50 relationships.
