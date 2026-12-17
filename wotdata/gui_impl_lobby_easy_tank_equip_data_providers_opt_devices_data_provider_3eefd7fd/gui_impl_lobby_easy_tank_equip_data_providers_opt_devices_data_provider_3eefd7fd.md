# gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider runtime API

- Module: gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:48Z
- Symbols: 152
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BaseDataProvider", 
    "BaseOptDeviceLoadoutModel", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IEasyTankEquipController", 
    "IItemsCache", 
    "ITEM_PRICE_ZERO", 
    "IWotPlusController", 
    "OptDevicesDataProvider", 
    "OptDevicesDemountInfo", 
    "OptDevicesPresetSlotInfo", 
    "OptDevicesPresetType", 
    "OptDevicesPriorities", 
    "OptionalDevicesPresetInfo", 
    "OrderedDict", 
    "PresetDisableReason", 
    "PresetInfo", 
    "ProposalDisableReason", 
    "REQ_CRITERIA", 
    "SlotInfo", 
    "TYPE_CHECKING", 
    "_logger", 
    "dependency", 
    "first", 
    "getDemountKitForOptDevice", 
    "isDemountKitApplicableTo", 
    "logging"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider._getCurrentPresetInfo

- Kind: method
- Signature: (self, defaultIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.applyNewPresetOnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getBalanceRemains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getCardLogStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresetPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isProposalDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isProposalSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.presets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.selectProposal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.selectStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.switchPreset

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.updateBalance

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDeviceTierArchetype", 
    "equipmentArchetype1", 
    "equipmentArchetype2", 
    "equipmentArchetype3", 
    "getDevices", 
    "linkedVehicleID", 
    "usagePercentage"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel._getDeviceTierArchetype

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel.getDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getModernized"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/wotlda/loadout_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.GUI_ITEM_TYPE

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_OptDevicesDataProvider__easyTankEquipController", 
    "_OptDevicesDataProvider__getAdvancedOptDevices", 
    "_OptDevicesDataProvider__getDemountNotPossiblePresetInfo", 
    "_OptDevicesDataProvider__getInstalledPresetInfo", 
    "_OptDevicesDataProvider__getOptDeviceIndex", 
    "_OptDevicesDataProvider__getOptDevices", 
    "_OptDevicesDataProvider__getOptDevicesForDemount", 
    "_OptDevicesDataProvider__getOptDevicesPresetInfo", 
    "_OptDevicesDataProvider__getOptDevicesPresetItems", 
    "_OptDevicesDataProvider__getPresetsInfo", 
    "_OptDevicesDataProvider__getSlotInfo", 
    "_OptDevicesDataProvider__getStandardOptDevices", 
    "_OptDevicesDataProvider__installOptDevices", 
    "_OptDevicesDataProvider__isAdvancedPresetNeeded", 
    "_OptDevicesDataProvider__isOptDevicesPresetInstalled", 
    "_OptDevicesDataProvider__isStandardPresetNeeded", 
    "_OptDevicesDataProvider__itemsCache", 
    "_OptDevicesDataProvider__setOptDevicesPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "isCurrentPresetDisableReasonChanged", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getAdvancedOptDevices

- Kind: method
- Signature: (self, optDevicesTags, standardOptDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "optDevicesTags", 
      "standardOptDevices"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getDemountNotPossiblePresetInfo

- Kind: method
- Signature: (presetType, presetItems, demountItemsPrice, demountKits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "presetType", 
      "presetItems", 
      "demountItemsPrice", 
      "demountKits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getInstalledPresetInfo

- Kind: method
- Signature: (self, presetType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDeviceIndex

- Kind: method
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevices

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesForDemount

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetInfo

- Kind: method
- Signature: (self, presetType, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "presetType", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetItems

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getPresetsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getSlotInfo

- Kind: method
- Signature: (self, optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getStandardOptDevices

- Kind: method
- Signature: (self, optDevicesTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevicesTags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__installOptDevices

- Kind: method
- Signature: (self, devices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "devices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isAdvancedPresetNeeded

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isOptDevicesPresetInstalled

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isStandardPresetNeeded

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__setOptDevicesPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.isCurrentPresetDisableReasonChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider", 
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
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OptDevicesDemountInfo__itemsCache", 
    "_OptDevicesDemountInfo__wotPlusController", 
    "getDemountPrice", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo.getDemountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetSlotInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ADVANCED", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPriorities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DELUXE_LEVEL_1", 
    "DELUXE_LEVEL_2", 
    "MODERNIZED_LEVEL_1", 
    "MODERNIZED_LEVEL_2", 
    "MODERNIZED_LEVEL_3", 
    "REGULAR", 
    "TROPHY_NOT_UPGRADED", 
    "TROPHY_UPGRADED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptionalDevicesPresetInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetDisableReason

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.ProposalDisableReason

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.SlotInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider._logger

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.first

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

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.getDemountKitForOptDevice

- Kind: function
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/demount_kit.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.isDemountKitApplicableTo

- Kind: function
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/demount_kit.py", 
    "first_line": 8, 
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

- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider._getCurrentPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.applyNewPresetOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getBalanceRemains (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getCardLogStatus (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresetPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isProposalDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.selectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.selectStatusChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.switchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.updateBalance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.isProposalSelected (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider.presets (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel._getDeviceTierArchetype (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel.getDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.BaseOptDeviceLoadoutModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController.config (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IEasyTankEquipController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getAdvancedOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getDemountNotPossiblePresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getInstalledPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDeviceIndex (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesForDemount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__getStandardOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__installOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isAdvancedPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isOptDevicesPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__isStandardPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._OptDevicesDataProvider__setOptDevicesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDataProvider — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo.getDemountPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesDemountInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetSlotInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPresetType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptDevicesPriorities — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OptionalDevicesPresetInfo — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetDisableReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.PresetInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.ProposalDisableReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider.SlotInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.opt_devices_data_provider — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:48Z | runtime_introspection | Read-only REPL inventory: 152 symbols and 150 relationships.
