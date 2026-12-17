# last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog runtime API

- Module: last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:55Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LSTankSetupConfirmDialog", 
    "TankSetupConfirmDialog", 
    "absolute_import"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.LSTankSetupConfirmDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_TankSetupConfirmDialog__items", 
    "_TankSetupConfirmDialog__startState", 
    "_TankSetupConfirmDialog__totalPrice", 
    "_TankSetupConfirmDialog__vehicleInvID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_buyNotRequiredAccept", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_itemsType", 
    "_mainContent", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "_transitToExchange", 
    "items", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._transitToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

### last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.LSTankSetupConfirmDialog — INHERITS → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._buyNotRequiredAccept (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._exchangeComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onInventoryResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._stateToContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._transitToExchange (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — INHERITS → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:55Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
