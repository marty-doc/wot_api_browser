# fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller runtime API

- Module: fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:51Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseBlock", 
    "FunCustomAbilitySlot", 
    "FunCustomShellSlot", 
    "FunCustomShellsSource", 
    "FunRandomCustomAbilitiesBlock", 
    "FunRandomCustomAbilitySlot", 
    "FunRandomCustomBaseBlock", 
    "FunRandomCustomShellSlot", 
    "FunRandomCustomShellsBlock", 
    "FunRandomHangarAmmunitionBlocksController", 
    "FunRandomLoadoutConstants", 
    "FunSubModesWatcher", 
    "HangarAmmunitionBlocksController", 
    "absolute_import", 
    "hasDesiredSubMode", 
    "tabUpdateFunc", 
    "typing"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseBlock__updateSlotKeyName", 
    "_createAmmunitionSlot", 
    "_createSlots", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateAmmunitionSlot", 
    "_updateEmptySlot", 
    "_updateSlotWithItem", 
    "_updateSlots", 
    "adapt", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._BaseBlock__updateSlotKeyName

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._createAmmunitionSlot

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._createSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getSectionLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._updateAmmunitionSlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._updateEmptySlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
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
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._updateSlots

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock.adapt

- Kind: method
- Signature: (self, viewModel, isFirst)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ability", 
    "command", 
    "fromCustomLayoutConfig", 
    "tooltipAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot.ability

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot.command

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot.fromCustomLayoutConfig

- Kind: method
- Signature: (cls, customAbilitiesConfig, layoutConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "customAbilitiesConfig", 
      "layoutConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_abilities.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot.tooltipAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "command", 
    "fromCustomLayoutConfig", 
    "fromShellItem", 
    "imageNameOverride", 
    "originalIndex", 
    "shell", 
    "tooltipOverride"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.command

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.fromCustomLayoutConfig

- Kind: method
- Signature: (cls, customShellsConfig, layoutConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "customShellsConfig", 
      "layoutConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_shells.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.fromShellItem

- Kind: method
- Signature: (cls, customShellsConfig, layoutConfig, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "customShellsConfig", 
      "layoutConfig", 
      "shell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_shells.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.imageNameOverride

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.originalIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.shell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.tooltipOverride

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellsSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CUSTOM", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getAmmunitionSlotModel", 
    "_getSectionName", 
    "_getSubModeCustomSlots", 
    "_updateSlotWithItem"
  ], 
  "bases": [
    "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock._getSubModeCustomSlots

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getTooltipAlias", 
    "setTooltipAlias"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_ability_slot.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot.getTooltipAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_ability_slot.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot.setTooltipAlias

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_ability_slot.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSetupLayout", 
    "_getSubModeCustomSlots", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getSubModeCustomSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getImageNameOverride", 
    "getOriginalIdx", 
    "getTooltipOverride", 
    "setCount", 
    "setImageNameOverride", 
    "setOriginalIdx", 
    "setTooltipOverride"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.getImageNameOverride

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.getOriginalIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.getTooltipOverride

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.setImageNameOverride

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.setOriginalIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.setTooltipOverride

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getAmmunitionSlotModel", 
    "_getSectionName", 
    "_getSubModeCustomSlots", 
    "_updateSlotWithItem"
  ], 
  "bases": [
    "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock._getSubModeCustomSlots

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_blocks_controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_updateFunRandomCustomAbilities", 
    "_updateFunRandomCustomShells"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomAbilities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomLoadoutConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_ABILITIES_GROUP", 
    "FUN_RANDOM_CUSTOM_ABILITIES", 
    "FUN_RANDOM_CUSTOM_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomLoadoutConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomLoadoutConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/fun_random_loadout_constants.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController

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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.tabUpdateFunc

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

- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._BaseBlock__updateSlotKeyName (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._createAmmunitionSlot (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._createSlots (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getAmmunitionSlotModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getInstalled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getKeySettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getLayout (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getSectionLayout (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getSectionName (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._getSetupLayout (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._updateAmmunitionSlot (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._updateEmptySlot (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._updateSlotWithItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock._updateSlots (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock.adapt (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock.createBlock (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock.updateBlock (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.BaseBlock — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot.fromCustomLayoutConfig (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot.ability (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot.command (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot.tooltipAlias (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomAbilitySlot — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.fromCustomLayoutConfig (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.fromShellItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.command (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.imageNameOverride (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.originalIndex (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.shell (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot.tooltipOverride (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunCustomShellsSource — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock._getAmmunitionSlotModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock._getSectionName (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock._getSubModeCustomSlots (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock._updateSlotWithItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitiesBlock — INHERITS → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot.getTooltipAlias (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot.setTooltipAlias (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomAbilitySlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getInstalled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getKeySettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getLayout (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getSetupLayout (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock._getSubModeCustomSlots (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock.createBlock (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.getCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.getImageNameOverride (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.getOriginalIdx (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.getTooltipOverride (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.setCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.setImageNameOverride (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.setOriginalIdx (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot.setTooltipOverride (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellSlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock._getSectionName (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock._getSubModeCustomSlots (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock._updateSlotWithItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomShellsBlock — INHERITS → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomCustomBaseBlock (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomAbilities (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomShells (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomHangarAmmunitionBlocksController — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomLoadoutConstants — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomLoadoutConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunRandomLoadoutConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController._updateShells (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController.prbDispatcher (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller.HangarAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_blocks_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:51Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 90 relationships.
