# gui.impl.battle.battle_page.ammunition_panel.blocks_controller runtime API

- Module: gui.impl.battle.battle_page.ammunition_panel.blocks_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:01Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AmmunitionBlocksController", 
    "ConsumablesBlock", 
    "ISettingsCore", 
    "PrebattleAmmunitionBlocksController", 
    "PrebattleShellAmmunitionSlot", 
    "PrebattleShellsBlock", 
    "RespawnAmmunitionBlocksController", 
    "RespawnConsumablesBlock", 
    "RespawnShellsBlock", 
    "ShellBattleState", 
    "ShellsBlock", 
    "TYPE_CHECKING", 
    "TankSetupConstants", 
    "_EMPTY_INT_COMPACT_DESCRIPTOR", 
    "absolute_import", 
    "dependency", 
    "tabUpdateFunc"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController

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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore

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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrebattleAmmunitionBlocksController__currentShellIntCD", 
    "_PrebattleAmmunitionBlocksController__nextShellIntCD", 
    "_PrebattleAmmunitionBlocksController__settingsCore", 
    "_updateShells", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController.onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getShellState", 
    "setShellState"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_shell_ammunition_slot.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot.getShellState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_shell_ammunition_slot.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot.setShellState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_shell_ammunition_slot.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PrebattleShellsBlock__getShellState", 
    "_getAmmunitionSlotModel", 
    "_updateSlotWithItem"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._PrebattleShellsBlock__getShellState

- Kind: method
- Signature: (self, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_updateConsumables", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController._updateConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getKeySettings"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getKeySettings"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellBattleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CURRENT", 
    "NEXT", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ShellsBlock__isAmmoNotFull", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateSlotWithItem", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._ShellsBlock__isAmmoNotFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants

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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants", 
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

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller._EMPTY_INT_COMPACT_DESCRIPTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.battle.battle_page.ammunition_panel.blocks_controller.tabUpdateFunc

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

- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.AmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getInstalled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getSectionName (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock.createBlock (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ConsumablesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.init (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.options (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot.getShellState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot.setShellState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellAmmunitionSlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._PrebattleShellsBlock__getShellState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.PrebattleShellsBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnConsumablesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock._getKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.RespawnShellsBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellBattleState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._ShellsBlock__isAmmoNotFull (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getInstalled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getSectionName (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock.createBlock (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock.updateBlock (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.ShellsBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.blocks_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:01Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 72 relationships.
