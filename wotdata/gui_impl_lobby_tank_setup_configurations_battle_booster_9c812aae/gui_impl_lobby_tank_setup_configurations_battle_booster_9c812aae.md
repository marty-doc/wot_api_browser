# gui.impl.lobby.tank_setup.configurations.battle_booster runtime API

- Module: gui.impl.lobby.tank_setup.configurations.battle_booster
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:32Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.configurations.battle_booster

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BaseTankSetupTabsController", 
    "BattleBoosterTabs", 
    "BattleBoostersTabsController", 
    "CrewBattleBoosterProvider", 
    "OptDeviceBattleBoosterProvider", 
    "tabUpdateFunc"
  ]
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController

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

### gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController._createViewModel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController", 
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

### gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController", 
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

### gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController.getProvider

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController", 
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

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoosterTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CREW", 
    "OPT_DEVICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateCrew", 
    "_updateOptDevice", 
    "getDefaultTab", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/battle_booster.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._updateCrew

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController", 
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

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._updateOptDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController", 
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

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/battle_booster.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/configurations/battle_booster.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_fillDescription", 
    "_fillHighlights", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._fillDescription

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._fillHighlights

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_fillDescription", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider._fillDescription

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.configurations.battle_booster.tabUpdateFunc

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

- gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController.getProvider (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BaseTankSetupTabsController — INHERITS → gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoosterTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._updateCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController._updateOptDevice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.BattleBoostersTabsController — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.CrewBattleBoosterProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider — DECLARES_METHOD → gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.battle_booster.OptDeviceBattleBoosterProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:32Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
