# gui.impl.lobby.tank_setup.configurations.shell runtime API

- Module: gui.impl.lobby.tank_setup.configurations.shell
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:33Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.configurations.shell

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BaseDealPanel", 
    "BaseTankSetupTabsController", 
    "ShellDealPanel", 
    "ShellProvider", 
    "ShellTabs", 
    "ShellTabsController", 
    "tabUpdateFunc"
  ]
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel._updateDisabled

- Kind: method
- Signature: (cls, prices, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prices", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "item", 
      "prices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.removeItem

- Kind: method
- Signature: (cls, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "prices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.updateAutoRenewalState

- Kind: method
- Signature: (cls, interactor, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "interactor", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, items, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "items", 
      "dealPanelModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createViewModel", 
    "_getAllProviders", 
    "_providers", 
    "getProvider"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController._createViewModel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController.getProvider

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/base.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "item", 
      "prices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/shell.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_fillSpecification", 
    "_itemsCache", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "updateArray", 
    "updateItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider._fillSpecification

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.fillArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "array", 
      "ctx", 
      "itemFilter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateArray

- Kind: method
- Signature: (self, array, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "array", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/shell.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateDefault", 
    "getDefaultTab"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/shell.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController._updateDefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController", 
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

### gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/shell.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.shell.tabUpdateFunc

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

- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseDealPanel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController.getProvider (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.BaseTankSetupTabsController — INHERITS → gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellDealPanel — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellProvider._fillSpecification (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.fillArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateArray (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController._updateDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.shell.ShellTabsController — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.shell.ShellTabs — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:33Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 25 relationships.
