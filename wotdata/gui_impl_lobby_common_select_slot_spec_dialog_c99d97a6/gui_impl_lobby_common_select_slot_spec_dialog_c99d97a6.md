# gui.impl.lobby.common.select_slot_spec_dialog runtime API

- Module: gui.impl.lobby.common.select_slot_spec_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:24Z
- Symbols: 186
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.select_slot_spec_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseSubModelView", 
    "BuyAndExchange", 
    "BuyAndExchangeBottomContentType", 
    "BuyAndExchangeStateEnum", 
    "CACHE_SYNC_REASON", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "Money", 
    "PriceModelBuilder", 
    "R", 
    "SelectSlotSpecDialog", 
    "SelectSlotSpecDialogContentModel", 
    "SelectSlotSpecDialogMainContent", 
    "SelectSlotSpecDialogModel", 
    "SelectSlotSpecDialogSlotModel", 
    "SelectSlotSpecDialogSpecModel", 
    "TContentModel", 
    "ViewSettings", 
    "Waiting", 
    "dependency", 
    "fillVehicleInfo", 
    "showDialog", 
    "showSingleDialogWithResultData", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange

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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._BuyAndExchange__acceptShouldDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._BuyAndExchange__exchange

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._BuyAndExchange__getExchangePanelState

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._BuyAndExchange__setLacksMoney

- Kind: method
- Signature: (self, lacksMoney, currencyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._buyAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._createExchangeContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._getCurrentDialogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._getStartStateByStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._needExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._needItemsForExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._onAcceptClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._skipNeedExchangeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._transitToExchange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._updatePrice

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange.stateChanged

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchangeBottomContentType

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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchangeBottomContentType._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchangeBottomContentType", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchangeStateEnum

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

### gui.impl.lobby.common.select_slot_spec_dialog.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache"
}

### gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache"
}

### gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache"
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money"
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money"
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money"
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money"
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money"
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money"
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money"
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_getCurrencyIterator", 
    "clearPriceModel", 
    "fillPriceItemModel", 
    "fillPriceModel", 
    "fillPriceModelByItemPrice", 
    "getPriceModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder._getCurrencyIterator

- Kind: method
- Signature: (cls, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "price"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.clearPriceModel

- Kind: method
- Signature: (cls, priceModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priceModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "array", 
      "price", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "cls", 
      "priceModel", 
      "price", 
      "action", 
      "defPrice", 
      "checkBalanceAvailability", 
      "priceID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.fillPriceModelByItemPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "priceModel", 
      "itemPrice", 
      "checkBalanceAvailability", 
      "priceID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.getPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "price", 
      "action", 
      "defPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SelectSlotSpecDialog__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyNotRequiredAccept", 
    "_finalize", 
    "_freeChange", 
    "_getAdditionalData", 
    "_initialize", 
    "_mainContent", 
    "_onAcceptClicked", 
    "_onInventoryResync", 
    "_onLoaded", 
    "_onLoading", 
    "_price", 
    "_skipNeedExchangeState", 
    "_slotIdx", 
    "_stateToContent", 
    "_vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._buyNotRequiredAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._onAcceptClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._onInventoryResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._skipNeedExchangeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAvailableSpecs", 
    "getAvailableSpecsType", 
    "getSelectedSpecIdx", 
    "getSlots", 
    "getSlotsType", 
    "getTargetSlotIdx", 
    "getVehicleInfoType", 
    "setAvailableSpecs", 
    "setSelectedSpecIdx", 
    "setSlots", 
    "setTargetSlotIdx", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getAvailableSpecs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getAvailableSpecsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getSelectedSpecIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getTargetSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.setAvailableSpecs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.setSelectedSpecIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.setTargetSlotIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel"
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_SelectSlotSpecDialogMainContent__setSelectedSpecIdx", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillSpecsModel", 
    "_slotIdx", 
    "_startIdx", 
    "_vehicle", 
    "getSelectedSlot", 
    "onLoading", 
    "setAvailableSpecs", 
    "setSlots"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent._SelectSlotSpecDialogMainContent__setSelectedSpecIdx

- Kind: method
- Signature: (self, model, slotData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "slotData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent._fillSpecsModel

- Kind: method
- Signature: (model, categories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "categories"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent.getSelectedSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent.setAvailableSpecs

- Kind: method
- Signature: (self, model, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent.setSlots

- Kind: method
- Signature: (self, model, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/select_slot_spec_dialog.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BUY_NOT_REQUIRED_PANEL", 
    "_initialize", 
    "changePrice", 
    "getChangePriceType", 
    "getMainContentType", 
    "mainContent"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel.changePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel"
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel.getChangePriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel.getMainContentType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel.mainContent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel"
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getSpecialization", 
    "setSpecialization"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_slot_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel.getSpecialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_slot_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel.setSpecialization

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_slot_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "setId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.select_slot_spec_dialog_slot_model.SelectSlotSpecDialogSlotModel"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_spec_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_spec_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_spec_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAvailableSpecs", 
    "getAvailableSpecsType", 
    "getSelectedSpecIdx", 
    "getSlots", 
    "getSlotsType", 
    "getTargetSlotIdx", 
    "getVehicleInfoType", 
    "setAvailableSpecs", 
    "setSelectedSpecIdx", 
    "setSlots", 
    "setTargetSlotIdx", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getAvailableSpecs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getAvailableSpecsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getSelectedSpecIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getTargetSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.setAvailableSpecs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.setSelectedSpecIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.setTargetSlotIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/select_slot_spec_dialog_content_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.TContentModel"
}

### gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings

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

### gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings", 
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

### gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings"
}

### gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings"
}

### gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings"
}

### gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings"
}

### gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings"
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.select_slot_spec_dialog.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.fillVehicleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehInfo", 
      "vehicle", 
      "separateIGRTag", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/vehicle_helper.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.showDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.showSingleDialogWithResultData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.select_slot_spec_dialog.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.common.select_slot_spec_dialog.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.BaseSubModelView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchangeBottomContentType — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchangeBottomContentType._initialize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchangeBottomContentType — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._BuyAndExchange__acceptShouldDisabled (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._BuyAndExchange__exchange (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._BuyAndExchange__getExchangePanelState (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._BuyAndExchange__setLacksMoney (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._buyAccept (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._createExchangeContent (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._finalize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._getCurrentDialogState (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._getStartStateByStats (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._needExchange (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._needItemsForExchange (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._stateToContent (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange._updatePrice (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange.stateChanged (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.BuyAndExchange — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money._copy (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.apply (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.copy (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.get (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.items (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.replace (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.Money.credits (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.Money.gold (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.clearPriceModel (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.fillPriceModelByItemPrice (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder.getPriceModel (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.PriceModelBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getAvailableSpecs (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getAvailableSpecsType (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getSelectedSpecIdx (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getTargetSlotIdx (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.setAvailableSpecs (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.setSelectedSpecIdx (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.setTargetSlotIdx (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent._SelectSlotSpecDialogMainContent__setSelectedSpecIdx (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent._fillSpecsModel (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent.getSelectedSlot (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent.setAvailableSpecs (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent.setSlots (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogMainContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel.getChangePriceType (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel.getMainContentType (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel.changePrice (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel.mainContent (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel.getSpecialization (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel.setSpecialization (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSlotModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel.getId (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel.setId (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialogSpecModel — INHERITS → gui.impl.gen.view_models.views.lobby.common.select_slot_spec_dialog_slot_model.SelectSlotSpecDialogSlotModel (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._finalize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._initialize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._onLoaded (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog._stateToContent (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.SelectSlotSpecDialog — INHERITS → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getAvailableSpecs (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getAvailableSpecsType (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getSelectedSpecIdx (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getTargetSlotIdx (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.setAvailableSpecs (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.setSelectedSpecIdx (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.setTargetSlotIdx (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.TContentModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.TContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.common.select_slot_spec_dialog.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — DECLARES_METHOD → gui.impl.lobby.common.select_slot_spec_dialog.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.common.select_slot_spec_dialog.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.select_slot_spec_dialog — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.common.select_slot_spec_dialog — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:24Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 184 relationships.
