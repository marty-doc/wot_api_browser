# gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider runtime API

- Module: gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:46Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseDataProvider", 
    "CardLogStatuses", 
    "Enum", 
    "Event", 
    "ITEM_PRICE_ZERO", 
    "PresetDisableReason", 
    "PresetInfo", 
    "ProposalDisableReason", 
    "SlotInfo", 
    "TYPE_CHECKING", 
    "ZERO_MONEY", 
    "first"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider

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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider._getCurrentPresetInfo

- Kind: method
- Signature: (self, defaultIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.applyNewPresetOnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getBalanceRemains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getCardLogStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getPresetPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isCurrentPresetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isProposalDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isProposalSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.presets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.selectProposal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.selectStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.switchPreset

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.updateBalance

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.CardLogStatuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "INSTALLED", 
    "NOT_SELECTED", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetDisableReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEMOUNT_NOT_POSSIBLE", 
    "NONE", 
    "NOT_ENOUGH_BUNKS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.ProposalDisableReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BUILT_IN_STYLE", 
    "NONE", 
    "NOT_FORMED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.SlotInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.first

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider._getCurrentPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.applyNewPresetOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getBalanceRemains (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getCardLogStatus (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getPresetPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isCurrentPresetDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isProposalDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.selectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.selectStatusChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.switchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.updateBalance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.isProposalSelected (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider.presets (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.CardLogStatuses — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.CardLogStatuses — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.Enum — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetDisableReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.ProposalDisableReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.SlotInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:46Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 36 relationships.
