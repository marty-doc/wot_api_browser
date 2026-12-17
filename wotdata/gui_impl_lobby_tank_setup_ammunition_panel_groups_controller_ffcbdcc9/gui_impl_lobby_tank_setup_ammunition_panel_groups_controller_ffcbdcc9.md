# gui.impl.lobby.tank_setup.ammunition_panel.groups_controller runtime API

- Module: gui.impl.lobby.tank_setup.ammunition_panel.groups_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:22Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AmmunitionGroupsController", 
    "HangarAmmunitionBlocksController", 
    "HangarAmmunitionGroupsController", 
    "RANDOM_GROUPS", 
    "prbDispatcherProperty"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_autoCreating", 
    "_controller", 
    "_createAmmunitionBlockController", 
    "_createViewModel", 
    "_getGroups", 
    "_isPrebattleSwitchDisabled", 
    "_isSwitchEnabled", 
    "_setupStates", 
    "_updateGroupModel", 
    "_vehicle", 
    "createGroupsModels", 
    "finalize", 
    "getCurrentSection", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "updateCurrentSection", 
    "updateGroupModel", 
    "updateGroupSectionModel", 
    "updateGroupsModels", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates

- Kind: method
- Signature: (self, setupSelectorModel, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setupSelectorModel", 
      "groupSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel

- Kind: method
- Signature: (self, viewModel, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection

- Kind: method
- Signature: (self, currentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel

- Kind: method
- Signature: (self, groupID, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "groupsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel

- Kind: method
- Signature: (self, sectionName, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionName", 
      "groupsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController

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

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController", 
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

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController", 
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

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/groups_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/groups_controller.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.prbDispatcherProperty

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.AmmunitionGroupsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:22Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 27 relationships.
