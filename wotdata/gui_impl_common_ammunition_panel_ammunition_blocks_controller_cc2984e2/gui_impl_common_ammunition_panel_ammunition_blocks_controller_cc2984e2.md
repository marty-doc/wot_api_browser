# gui.impl.common.ammunition_panel.ammunition_blocks_controller runtime API

- Module: gui.impl.common.ammunition_panel.ammunition_blocks_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:06Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.impl.common.ammunition_panel.ammunition_blocks_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AmmunitionBlocksController", 
    "AmmunitionItemsSection", 
    "AmmunitionShellsSection", 
    "BaseAmmunitionBlocksController", 
    "BattleAbilitiesBlock", 
    "BattleBoostersBlock", 
    "ConsumablesBlock", 
    "OptDeviceBlock", 
    "ShellsBlock", 
    "TabsController", 
    "TankSetupConstants", 
    "absolute_import", 
    "tabUpdateFunc", 
    "typing"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController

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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateBattleAbilities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateBattleBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateOptDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getName", 
    "getNewItemsCount", 
    "getSlots", 
    "getSlotsType", 
    "getType", 
    "getVehicle", 
    "getVehicleType", 
    "setName", 
    "setNewItemsCount", 
    "setSlots", 
    "setType", 
    "setVehicle", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getNewItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setNewItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getInstalledCount", 
    "getIsWarning", 
    "getMaxCount", 
    "setInstalledCount", 
    "setIsWarning", 
    "setMaxCount"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_section.AmmunitionItemsSection"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.getInstalledCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.getIsWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.getMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.setInstalledCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.setIsWarning

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.setMaxCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ctx", 
    "_currentSection", 
    "_getTabs", 
    "_sections", 
    "_vehicle", 
    "addSections", 
    "getCurrentSection", 
    "getSectionsByGroup", 
    "updateCurrentSection", 
    "updateVehicle"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.addSections

- Kind: method
- Signature: (self, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.getCurrentSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.updateCurrentSection

- Kind: method
- Signature: (self, currentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleAbilitiesBlock__epicMetaGameCtrl", 
    "_BattleAbilitiesBlock__sessionProvider", 
    "_RANK", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_getSlotCategoryName", 
    "_setRankIcon", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getSlotCategoryName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._setRankIcon

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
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
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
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
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getInstalled", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock", 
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
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock", 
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
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock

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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_getSlot", 
    "_updateEmptySlot", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "_updateSpecializations", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getSlot

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._updateEmptySlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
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
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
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
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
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
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._updateSpecializations

- Kind: method
- Signature: (self, slotModel, slotItem, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock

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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._ShellsBlock__isAmmoNotFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_autoCreating", 
    "_createViewModel", 
    "_getTabs", 
    "_tabs", 
    "createTabModels", 
    "getDefaultTab", 
    "isVisited", 
    "setVisited", 
    "tabOrderKey", 
    "tabs", 
    "updateTabModel", 
    "updateTabModels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.createTabModels

- Kind: method
- Signature: (self, tabsArray, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabsArray"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.isVisited

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.setVisited

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController"
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.updateTabModel

- Kind: method
- Signature: (self, tabName, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabName", 
      "tabsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.updateTabModels

- Kind: method
- Signature: (self, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TankSetupConstants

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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_blocks_controller.TankSetupConstants", 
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

### gui.impl.common.ammunition_panel.ammunition_blocks_controller.tabUpdateFunc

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

- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateBattleAbilities (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getNewItemsCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getSlots (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getSlotsType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getVehicle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.getVehicleType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setNewItemsCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setSlots (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setVehicle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection.setVehicleType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionItemsSection — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.getInstalledCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.getIsWarning (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.getMaxCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.setInstalledCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.setIsWarning (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection.setMaxCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionShellsSection — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_section.AmmunitionItemsSection (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController._getTabs (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.addSections (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.getCurrentSection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.updateCurrentSection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController.updateVehicle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController — INHERITS → gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._getSlotCategoryName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._setRankIcon (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleAbilitiesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.BattleBoostersBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ConsumablesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._getSlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._updateEmptySlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock._updateSpecializations (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.OptDeviceBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._ShellsBlock__isAmmoNotFull (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock.updateBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.ShellsBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController._createViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController._getTabs (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.createTabModels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.isVisited (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.setVisited (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.updateTabModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.updateTabModels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController.tabs (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TabsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TankSetupConstants — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_blocks_controller.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_blocks_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:06Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 102 relationships.
