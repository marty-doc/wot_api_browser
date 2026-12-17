# gui.impl.lobby.tank_setup.dialogs.confirm_dialog runtime API

- Module: gui.impl.lobby.tank_setup.dialogs.confirm_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:35Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AmmunitionBuyBottomContent", 
    "AmmunitionBuyMainContent", 
    "AmmunitionBuyModel", 
    "BuyAndExchange", 
    "BuyAndExchangeStateEnum", 
    "ConfirmBottomContentType", 
    "ExchangeContentResult", 
    "FittingTypes", 
    "R", 
    "REQ_CRITERIA", 
    "TankSetupConfirmDialog", 
    "TankSetupConstants", 
    "TankSetupExitConfirmDialog", 
    "ViewSettings", 
    "ZERO_MONEY", 
    "_SECTION_TO_FITTING_TYPE", 
    "_logger", 
    "isFreeInstalling", 
    "logging"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AmmunitionBuyMainContent__filterCriteria", 
    "_AmmunitionBuyMainContent__lacksItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillItems", 
    "onLoading", 
    "updateFilter"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent._AmmunitionBuyMainContent__lacksItem

- Kind: method
- Signature: (self, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent._fillItems

- Kind: method
- Signature: (self, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent.updateFilter

- Kind: method
- Signature: (self, filterCriteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterCriteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "dealPanel", 
    "getApplyForAllVehiclesByType", 
    "getDealPanelType", 
    "getMainContentType", 
    "getVehicleType", 
    "getWithRollback", 
    "mainContent", 
    "setApplyForAllVehiclesByType", 
    "setVehicleType", 
    "setWithRollback"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/ammunition_buy_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getApplyForAllVehiclesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/ammunition_buy_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/ammunition_buy_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getMainContentType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/ammunition_buy_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/ammunition_buy_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getWithRollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/ammunition_buy_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.mainContent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setApplyForAllVehiclesByType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/ammunition_buy_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/ammunition_buy_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setWithRollback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/ammunition_buy_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_BuyAndExchange__acceptShouldDisabled", 
    "_BuyAndExchange__exchange", 
    "_BuyAndExchange__getExchangePanelState", 
    "_BuyAndExchange__price", 
    "_BuyAndExchange__setLacksMoney", 
    "_BuyAndExchange__stateMachine", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyAccept", 
    "_buyNotRequiredAccept", 
    "_createExchangeContent", 
    "_exchangeComplete", 
    "_exchangeContent", 
    "_finalize", 
    "_getCurrentDialogState", 
    "_getStartStateByStats", 
    "_initialize", 
    "_needExchange", 
    "_needItemsForExchange", 
    "_onAcceptClicked", 
    "_onInventoryResync", 
    "_onLoading", 
    "_skipNeedExchangeState", 
    "_stateToContent", 
    "_transitToExchange", 
    "_updatePrice", 
    "createToolTipContent", 
    "stateChanged"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__acceptShouldDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__exchange

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__getExchangePanelState

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__setLacksMoney

- Kind: method
- Signature: (self, lacksMoney, currencyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lacksMoney", 
      "currencyType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._buyAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._createExchangeContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._getCurrentDialogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._getStartStateByStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._needExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._needItemsForExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onAcceptClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._skipNeedExchangeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._transitToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._updatePrice

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange.stateChanged

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/buy_and_exchange.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchangeStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SAVE_SLOTS_CONTENT", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/confirm_bottom_content_type.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ExchangeContentResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INVALID_VALUE", 
    "IS_OK", 
    "SERVER_ERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "EQUIPMENT", 
    "MODULE", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "POST_PROGRESSION_MODIFICATION", 
    "POST_PROGRESSION_PAIR_MODIFICATION", 
    "SHELL", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/fitting_types.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog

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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._transitToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog", 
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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants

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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants", 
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

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_TankSetupExitConfirmDialog__isChangedInInventory", 
    "_TankSetupExitConfirmDialog__isNeedToCheckCount", 
    "_TankSetupExitConfirmDialog__rollBack", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getAdditionalData", 
    "_onCancelClicked", 
    "_onInventoryResync", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isChangedInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isNeedToCheckCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onCancelClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/confirm_dialog.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.tank_setup.dialogs.confirm_dialog.isFreeInstalling

- Kind: function
- Signature: (item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/dialog_helpers/ammunition_buy_helper.py", 
    "first_line": 21, 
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

- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyBottomContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent._AmmunitionBuyMainContent__lacksItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent.updateFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyMainContent — INHERITS → gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getApplyForAllVehiclesByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getMainContentType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.getWithRollback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setApplyForAllVehiclesByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.setWithRollback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel.mainContent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.AmmunitionBuyModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__acceptShouldDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__getExchangePanelState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._BuyAndExchange__setLacksMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._buyAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._createExchangeContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._getCurrentDialogState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._getStartStateByStats (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._needExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._needItemsForExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange._updatePrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange.stateChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.BuyAndExchange — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ConfirmBottomContentType — INHERITS → gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ExchangeContentResult — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.FittingTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog — INHERITS → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isChangedInInventory (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isNeedToCheckCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onCancelClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupExitConfirmDialog — INHERITS → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.dialogs.confirm_dialog — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:35Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 88 relationships.
