# gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider runtime API

- Module: gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:47Z
- Symbols: 109
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseDataProvider", 
    "CrewDataProvider", 
    "CrewPresetInfo", 
    "CrewPresetType", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "PresetDisableReason", 
    "PresetInfo", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "TYPE_CHECKING", 
    "VEHICLE_TAGS", 
    "checkForTags", 
    "dependency", 
    "nations", 
    "sortCrew"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider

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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider._getCurrentPresetInfo

- Kind: method
- Signature: (self, defaultIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.applyNewPresetOnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getBalanceRemains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getCardLogStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresetPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isProposalDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isProposalSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.presets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.selectProposal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.selectStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.switchPreset

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.updateBalance

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "EXPERIENCED_PRESET_NUMBER", 
    "NEW_CREW_PRESET_NUMBER", 
    "NEW_TANKMAN_INV_ID", 
    "PRESET_INDEXES", 
    "_CrewDataProvider__getExperiencedTankmen", 
    "_CrewDataProvider__getFilterByTankmanRoleCriteria", 
    "_CrewDataProvider__getFreeBerthsCount", 
    "_CrewDataProvider__getInitialFilterCriteria", 
    "_CrewDataProvider__getInventoryTankmen", 
    "_CrewDataProvider__getPresetInfo", 
    "_CrewDataProvider__getSortedTankmen", 
    "_CrewDataProvider__getSortedTankmenByRoles", 
    "_CrewDataProvider__getSortedTankmenForTTC", 
    "_CrewDataProvider__getTankmanCandidateForRole", 
    "_CrewDataProvider__hasNotSuitableTankmen", 
    "_CrewDataProvider__isEnoughBunksForPreset", 
    "_CrewDataProvider__isExperiencedPresetNeeded", 
    "_CrewDataProvider__isExperiencedTankmenPresetInstalled", 
    "_CrewDataProvider__itemsCache", 
    "_CrewDataProvider__itemsFactory", 
    "_CrewDataProvider__setTankmenForApplying", 
    "_CrewDataProvider__setTankmenPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getExperiencedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getFilterByTankmanRoleCriteria

- Kind: method
- Signature: (self, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanRole"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getFreeBerthsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getInventoryTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getPresetInfo

- Kind: method
- Signature: (self, installed, presetType, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "installed", 
      "presetType", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmen

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmenByRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmenForTTC

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getTankmanCandidateForRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sortedTankmenByRating", 
      "experiencedTankmen", 
      "tankmanInVehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__hasNotSuitableTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isEnoughBunksForPreset

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isExperiencedPresetNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isExperiencedTankmenPresetInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__setTankmenForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__setTankmenPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider", 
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
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EXPERIENCED", 
    "NEW_CREW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache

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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetDisableReason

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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA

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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria"
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.checkForTags

- Kind: function
- Signature: (vTags, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vTags", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.sortCrew

- Kind: function
- Signature: (crewItems, crewRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "crewItems", 
      "crewRoles"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3113, 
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

- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider._getCurrentPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.applyNewPresetOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getBalanceRemains (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getCardLogStatus (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresetPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isProposalDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.selectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.selectStatusChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.switchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.updateBalance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.isProposalSelected (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider.presets (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.BaseDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getExperiencedTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getFilterByTankmanRoleCriteria (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getFreeBerthsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getInventoryTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmenByRoles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getSortedTankmenForTTC (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__getTankmanCandidateForRole (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__hasNotSuitableTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isEnoughBunksForPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isExperiencedPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__isExperiencedTankmenPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__setTankmenForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._CrewDataProvider__setTankmenPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewDataProvider — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetInfo — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.CrewPresetType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetDisableReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.PresetInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.crew_data_provider — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:47Z | runtime_introspection | Read-only REPL inventory: 109 symbols and 107 relationships.
