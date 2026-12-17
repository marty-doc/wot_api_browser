# gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller runtime API

- Module: gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:21Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AmmunitionBlocksController", 
    "HangarAmmunitionBlocksController", 
    "ISettingsCore", 
    "ShellCounterMapping", 
    "TankSetupConstants", 
    "dependency", 
    "prbDispatcherProperty", 
    "tabUpdateFunc"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createViewModel", 
    "_updateBattleAbilities", 
    "_updateBattleBoosters", 
    "_updateConsumables", 
    "_updateOptDevices", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HangarAmmunitionBlocksController__isDisabled", 
    "_updateShells", 
    "prbDispatcher", 
    "settingsCore"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/blocks_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ShellCounterMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants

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

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants", 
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

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.tabUpdateFunc

- Kind: function
- Signature: (tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 10, 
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

- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ShellCounterMapping — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:21Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 38 relationships.
