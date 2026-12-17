# gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance runtime API

- Module: gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:37Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CurrentBalanceModel", 
    "fillViewModelsArray", 
    "initBalance"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getCurrencyType", 
    "getCurrencyValue", 
    "setCurrencyType", 
    "setCurrencyValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/sub_views/current_balance_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/sub_views/current_balance_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/sub_views/current_balance_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/sub_views/current_balance_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/sub_views/current_balance_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.initBalance

- Kind: function
- Signature: (balanceArray, currencies, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "balanceArray", 
      "currencies", 
      "itemsCache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/dialog_helpers/balance.py", 
    "first_line": 5, 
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

- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:37Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 6 relationships.
