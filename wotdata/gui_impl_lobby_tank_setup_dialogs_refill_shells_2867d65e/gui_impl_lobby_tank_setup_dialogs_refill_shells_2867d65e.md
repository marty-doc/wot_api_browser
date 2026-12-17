# gui.impl.lobby.tank_setup.dialogs.refill_shells runtime API

- Module: gui.impl.lobby.tank_setup.dialogs.refill_shells
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:39Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.dialogs.refill_shells

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BuyAndExchange", 
    "BuyAndExchangeStateEnum", 
    "ConfirmBottomContentType", 
    "ExchangeContentResult", 
    "ExitFromShellsConfirm", 
    "FittingTypes", 
    "ITEM_PRICE_ZERO", 
    "MultipleItemsContent", 
    "PriceBottomContent", 
    "R", 
    "RefillShells", 
    "RefillShellsModel", 
    "ViewSettings", 
    "typing"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange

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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__acceptShouldDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__exchange

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__getExchangePanelState

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__setLacksMoney

- Kind: method
- Signature: (self, lacksMoney, currencyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._buyAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._createExchangeContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._getCurrentDialogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._getStartStateByStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._needExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._needItemsForExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onAcceptClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._skipNeedExchangeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._transitToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._updatePrice

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange.stateChanged

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchangeStateEnum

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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType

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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExchangeContentResult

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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExitFromShellsConfirm__rollBack", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getAdditionalData", 
    "_onCancelClicked", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._onCancelClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes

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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_confirmedItemsPacker", 
    "_determineItemsType", 
    "_fillItems", 
    "_items", 
    "_itemsType", 
    "onLoading"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent._determineItemsType

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent._fillItems

- Kind: method
- Signature: (self, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PriceBottomContent__itemsCache", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "defPrice"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_RefillShells__price", 
    "_RefillShells__shells", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_buyNotRequiredAccept", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_mainContent", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/refill_shells.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "dealPanel", 
    "getDealPanelType", 
    "getMainContentType", 
    "getWithRollback", 
    "mainContent", 
    "setWithRollback"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/refill_shells_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/refill_shells_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getMainContentType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/refill_shells_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getWithRollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/refill_shells_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.mainContent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.setWithRollback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/refill_shells_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings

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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings", 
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

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__acceptShouldDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__getExchangePanelState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._BuyAndExchange__setLacksMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._buyAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._createExchangeContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._getCurrentDialogState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._getStartStateByStats (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._needExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._needItemsForExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange._updatePrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange.stateChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.BuyAndExchange — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ConfirmBottomContentType — INHERITS → gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExchangeContentResult — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._onCancelClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ExitFromShellsConfirm — INHERITS → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.FittingTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent._determineItemsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.MultipleItemsContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.PriceBottomContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getMainContentType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.getWithRollback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.setWithRollback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel.mainContent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShellsModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells — INHERITS → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.refill_shells.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.refill_shells — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:39Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 67 relationships.
