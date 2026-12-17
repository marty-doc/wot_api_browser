# gui.impl.lobby.easy_tank_equip.cards.shells_card runtime API

- Module: gui.impl.lobby.easy_tank_equip.cards.shells_card
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:44Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.cards.shells_card

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseCard", 
    "BasePreset", 
    "ShellsCard", 
    "ShellsPreset", 
    "ShellsPresetModel", 
    "ShellsPresetSlotModel", 
    "VehicleMechanicModel", 
    "fillVehicleMechanicModel", 
    "fillViewModelsArray", 
    "typing"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard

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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._BaseCard__fillPresetsModels

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._BaseCard__fillProposalModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onPresetsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onPricesUpdated

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onSwitchPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset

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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.fillPresetModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.fillSlotInfoModel

- Kind: method
- Signature: (cls, model, slotInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.getPresetModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.updatePresetModelPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset", 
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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard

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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/shells_card.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ShellsPreset__fillPresetItemsModels", 
    "_ShellsPreset__fillPresetSlotModel", 
    "fillPresetModel", 
    "getPresetModel"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset._ShellsPreset__fillPresetItemsModels

- Kind: method
- Signature: (cls, model, presetInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "presetInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/shells_card.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset._ShellsPreset__fillPresetSlotModel

- Kind: method
- Signature: (cls, model, presetSlotInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "presetSlotInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/shells_card.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset.fillPresetModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset", 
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
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/shells_card.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset.getPresetModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/shells_card.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel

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

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/shells_preset_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/shells_preset_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/shells_preset_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/shells_preset_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/shells_preset_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/shells_preset_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel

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
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/shells_preset_slot_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel.getInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/shells_preset_slot_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel.info

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel"
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MIN_SPECIAL_PRIORITY", 
    "_initialize", 
    "getHasVideo", 
    "getName", 
    "getPriority", 
    "getRank", 
    "setHasVideo", 
    "setName", 
    "setPriority", 
    "setRank"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getHasVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setHasVideo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setPriority

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_mechanic_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.fillVehicleMechanicModel

- Kind: function
- Signature: (mechanicModel, mechanicItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mechanicModel", 
      "mechanicItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.cards.shells_card.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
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

- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BaseCard — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.fillSlotInfoModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset.updatePresetModelPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.BasePreset — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsCard — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.getType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.setItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel.setType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetModel — INHERITS → gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model.PresetModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel.getInfoType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel.info (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPresetSlotModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset._ShellsPreset__fillPresetItemsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset._ShellsPreset__fillPresetSlotModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset.fillPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset.getPresetModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.ShellsPreset — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BasePreset (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getHasVideo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getPriority (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.getRank (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setHasVideo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setPriority (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel.setRank (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.cards.shells_card.VehicleMechanicModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.cards.shells_card — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:44Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 47 relationships.
