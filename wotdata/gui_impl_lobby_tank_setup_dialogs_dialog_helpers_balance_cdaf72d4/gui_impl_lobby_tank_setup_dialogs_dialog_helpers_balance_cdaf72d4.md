# gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance runtime API

- Module: gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:03:09Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 9, 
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
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.getCurrencyValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel.setCurrencyValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.CurrentBalanceModel"
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.dialogs.dialog_helpers.balance.initBalance

- Kind: function
- Signature: (balanceArray, currencies, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T23:03:09Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 6 relationships.
