# gui.impl.lobby.dialogs.buy_and_exchange runtime API

- Module: gui.impl.lobby.dialogs.buy_and_exchange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:26Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.buy_and_exchange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BuyAndExchange", 
    "BuyAndExchangeBottomContentType", 
    "BuyAndExchangeEventEnum", 
    "BuyAndExchangeStateEnum", 
    "BuyAndExchangeStateMachine", 
    "Currency", 
    "DialogWithExchange", 
    "ExchangeContent", 
    "ExchangeContentResult", 
    "ExchangeDialogState", 
    "ExchangeMoneyInfo", 
    "FullScreenDialogView", 
    "R", 
    "TViewModel", 
    "_logger", 
    "canBuyWithGoldExchange", 
    "decorators", 
    "logging", 
    "patched_typing", 
    "typing"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange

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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._BuyAndExchange__acceptShouldDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._BuyAndExchange__exchange

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._BuyAndExchange__getExchangePanelState

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._BuyAndExchange__setLacksMoney

- Kind: method
- Signature: (self, lacksMoney, currencyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._buyAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._createExchangeContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._getCurrentDialogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._getStartStateByStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._needExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._needItemsForExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._onAcceptClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._skipNeedExchangeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._transitToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._updatePrice

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange.stateChanged

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeBottomContentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEAL_PANEL", 
    "EXCHANGE_PANEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeBottomContentType._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeBottomContentType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/buy_and_exchange_bottom_content_type.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeEventEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACCEPT_CLICKED", 
    "CAN_BUY", 
    "CAN_NOT_BUY", 
    "EXCHANGE_COMPLETED", 
    "EXCHANGE_VALIDATION_ERROR", 
    "NEED_EXCHANGE", 
    "START_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateEnum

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

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_configuredStates", 
    "getCurrentContentType", 
    "getCurrentState", 
    "isCurrentState", 
    "run", 
    "stop", 
    "transit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine._configuredStates

- Kind: method
- Signature: (self, startState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.getCurrentContentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.getCurrentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.isCurrentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.transit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "exchangePanel", 
    "getBottomContentType", 
    "getExchangePanelType", 
    "getExchangeState", 
    "getLacksMoneyType", 
    "lacksMoney", 
    "setBottomContentType", 
    "setExchangeState"
  ], 
  "bases": [
    "gui.impl.gen.view_models.windows.full_screen_dialog_window_model.FullScreenDialogWindowModel"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialog_with_exchange.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.exchangePanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange"
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.getBottomContentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialog_with_exchange.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.getExchangePanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialog_with_exchange.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.getExchangeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialog_with_exchange.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.getLacksMoneyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialog_with_exchange.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.lacksMoney

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange"
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.setBottomContentType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialog_with_exchange.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.setExchangeState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialog_with_exchange.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ExchangeContent__fillItemsModel", 
    "_ExchangeContent__fillRateModel", 
    "_ExchangeContent__onOpenAllDiscountsWindow", 
    "_ExchangeContent__onSelectedAmountChanged", 
    "_ExchangeContent__updateTooltipInformation", 
    "_ExchangeContent__validateCount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_getAvailableGoldAmount", 
    "_removeListeners", 
    "_updateDiscountInfo", 
    "createToolTipContent", 
    "exchange", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__fillItemsModel

- Kind: method
- Signature: (self, fromItemCount, toItemCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fromItemCount", 
      "toItemCount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__fillRateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__onOpenAllDiscountsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__onSelectedAmountChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__updateTooltipInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__validateCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._getAvailableGoldAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._updateDiscountInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent.exchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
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

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needItem"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContentResult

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

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeDialogState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "NOT_POSSIBLE", 
    "NOT_REQUIRED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeDialogState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeDialogState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/exchange_dialog_state.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ExchangeMoneyInfo__itemsCache", 
    "_ExchangeMoneyInfo__walletController", 
    "getMaxCount", 
    "getType", 
    "isAvailable", 
    "isEnough", 
    "updateItemModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.getMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.isEnough

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.updateItemModel

- Kind: method
- Signature: (self, viewModel, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_FullScreenDialogView__createCurrencyTooltip", 
    "_FullScreenDialogView__setStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_itemsCache", 
    "_onAccept", 
    "_onAcceptClicked", 
    "_onCancel", 
    "_onCancelClicked", 
    "_onExitClicked", 
    "_onInventoryResync", 
    "_onLoading", 
    "_removeListeners", 
    "_setBaseParams", 
    "_setTitleArgs", 
    "_stats", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._FullScreenDialogView__createCurrencyTooltip

- Kind: method
- Signature: (self, event, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._FullScreenDialogView__setStats

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onAcceptClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onCancelClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onExitClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._setBaseParams

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._setTitleArgs

- Kind: method
- Signature: (self, arrModel, frmtArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arrModel", 
      "frmtArgs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView"
}

### gui.impl.lobby.dialogs.buy_and_exchange._logger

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

### gui.impl.lobby.dialogs.buy_and_exchange.canBuyWithGoldExchange

- Kind: function
- Signature: (price, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "price", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/fitting_item.py", 
    "first_line": 86, 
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

- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeBottomContentType — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeBottomContentType._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeBottomContentType — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeEventEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine._configuredStates (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.getCurrentContentType (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.getCurrentState (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.isCurrentState (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.run (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.stop (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine.transit (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchangeStateMachine — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._BuyAndExchange__acceptShouldDisabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._BuyAndExchange__exchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._BuyAndExchange__getExchangePanelState (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._BuyAndExchange__setLacksMoney (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._buyAccept (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._createExchangeContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._getCurrentDialogState (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._getStartStateByStats (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._needExchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._needItemsForExchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._stateToContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange._updatePrice (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange.stateChanged (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.getBottomContentType (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.getExchangePanelType (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.getExchangeState (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.getLacksMoneyType (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.setBottomContentType (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.setExchangeState (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — DECLARES_PROPERTY → gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.exchangePanel (Runtime property descriptor)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — DECLARES_PROPERTY → gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange.lacksMoney (Runtime property descriptor)
- gui.impl.lobby.dialogs.buy_and_exchange.DialogWithExchange — INHERITS → gui.impl.gen.view_models.windows.full_screen_dialog_window_model.FullScreenDialogWindowModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContentResult — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__fillItemsModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__fillRateModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__onOpenAllDiscountsWindow (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__onSelectedAmountChanged (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__updateTooltipInformation (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._ExchangeContent__validateCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._addListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._getAvailableGoldAmount (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._removeListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent._updateDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent.exchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeContent — INHERITS → gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeDialogState — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeDialogState._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeDialogState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.getMaxCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.isAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.isEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo.updateItemModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.ExchangeMoneyInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._FullScreenDialogView__createCurrencyTooltip (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._FullScreenDialogView__setStats (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._addListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onAccept (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onCancel (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onCancelClicked (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onExitClicked (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._setBaseParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView._setTitleArgs (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — DECLARES_PROPERTY → gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange.FullScreenDialogView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.buy_and_exchange — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.buy_and_exchange — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.dialogs.buy_and_exchange — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.dialogs.buy_and_exchange — IMPORTS → py2to3.patched_typing (Runtime module namespace reference)
- gui.impl.lobby.dialogs.buy_and_exchange — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:26Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 99 relationships.
