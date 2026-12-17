# gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider runtime API

- Module: gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:46Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BaseDataProvider", 
    "ConsumableTagsInfo", 
    "ConsumablesDataProvider", 
    "ConsumablesPresetInfo", 
    "ConsumablesPresetSlotInfo", 
    "ConsumablesPresetType", 
    "EasyTankEquip", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_PRICE_ZERO", 
    "List", 
    "NamedTuple", 
    "OrderedDict", 
    "PresetInfo", 
    "REQ_CRITERIA", 
    "SlotInfo", 
    "TYPE_CHECKING", 
    "_logger", 
    "dependency", 
    "first", 
    "getEasyTankEquipSetting", 
    "logging", 
    "setEasyTankEquipSetting"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_getCurrentPresetInfo", 
    "_getPresetDataForApplying", 
    "applyNewPresetOnVehicle", 
    "finalize", 
    "getBalanceRemains", 
    "getCardLogStatus", 
    "getCurrentPresetItemsIds", 
    "getPresetDataForApplying", 
    "getPresetPrice", 
    "getPresets", 
    "initialize", 
    "isCurrentPresetDisableReasonChanged", 
    "isCurrentPresetDisabled", 
    "isCurrentPresetDisabledForApplying", 
    "isProposalDisabled", 
    "isProposalSelected", 
    "presets", 
    "revertChangesFromSelectedPreset", 
    "saveAccountSettings", 
    "selectProposal", 
    "selectStatusChanged", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "switchPreset", 
    "updateBalance", 
    "updatePresets"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider._getCurrentPresetInfo

- Kind: method
- Signature: (self, defaultIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.applyNewPresetOnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getBalanceRemains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getCardLogStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresetPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isProposalDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isProposalSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.presets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.selectProposal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.selectStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.switchPreset

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.updateBalance

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ConsumableTagsInfo(includedTags, excludedTags)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "excludedTags", 
    "includedTags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ConsumableTagsInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ConsumableTagsInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo.excludedTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo.includedTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "DEFAULT_CONFIG", 
    "PRESETS_ORDER", 
    "REPLACE_CONSUMABLES_MAP", 
    "_ConsumablesDataProvider__addBuiltInConsumables", 
    "_ConsumablesDataProvider__cutPresetItems", 
    "_ConsumablesDataProvider__getConsumable", 
    "_ConsumablesDataProvider__getConsumablesPresetInfo", 
    "_ConsumablesDataProvider__getConsumablesPresetItems", 
    "_ConsumablesDataProvider__getConsumablesPresetsConfig", 
    "_ConsumablesDataProvider__getPresetsInfo", 
    "_ConsumablesDataProvider__getSlotInfo", 
    "_ConsumablesDataProvider__isConsumablesPresetInstalled", 
    "_ConsumablesDataProvider__itemsCache", 
    "_ConsumablesDataProvider__removeDuplicatePresets", 
    "_ConsumablesDataProvider__replaceConsumables", 
    "_ConsumablesDataProvider__setConsumablesPresets", 
    "_ConsumablesDataProvider__sortPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "saveAccountSettings", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__addBuiltInConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__cutPresetItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasBuiltIn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumable

- Kind: method
- Signature: (self, itemTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetInfo

- Kind: method
- Signature: (self, presetType, consumables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "presetType", 
      "consumables"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetItems

- Kind: method
- Signature: (self, consumables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumables"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getPresetsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getSlotInfo

- Kind: method
- Signature: (self, consumable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__isConsumablesPresetInstalled

- Kind: method
- Signature: (self, consumables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumables"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__removeDuplicatePresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__replaceConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__setConsumablesPresets

- Kind: method
- Signature: (self, presetConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__sortPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetSlotInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ADVANCED", 
    "IMPROVED", 
    "STANDARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.EasyTankEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CONSUMABLES_CARD_PRESET_SLOTS_ORDER", 
    "CONSUMABLES_CARD_SELECTED_PRESET_INDEX", 
    "EASY_TANK_EQUIP_SETTINGS", 
    "SHELLS_CARD_SELECTED_PRESET_INDEX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.GUI_ITEM_TYPE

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.PresetInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.SlotInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider._logger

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.first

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

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.getEasyTankEquipSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/easy_tank_equip/easy_tank_equip_helpers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.setEasyTankEquipSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/easy_tank_equip/easy_tank_equip_helpers.py", 
    "first_line": 22, 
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

- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider._getCurrentPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.applyNewPresetOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getBalanceRemains (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getCardLogStatus (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresetPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isProposalDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.selectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.selectStatusChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.switchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.updateBalance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.isProposalSelected (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider.presets (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.BaseDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._make (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo._replace (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo.excludedTags (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo.includedTags (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumableTagsInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__addBuiltInConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__cutPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumable (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetsConfig (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__isConsumablesPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__removeDuplicatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__replaceConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__setConsumablesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._ConsumablesDataProvider__sortPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesDataProvider — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetInfo — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetSlotInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.ConsumablesPresetType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.EasyTankEquip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.PresetInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider.SlotInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.consumables_data_provider — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:46Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 101 relationships.
