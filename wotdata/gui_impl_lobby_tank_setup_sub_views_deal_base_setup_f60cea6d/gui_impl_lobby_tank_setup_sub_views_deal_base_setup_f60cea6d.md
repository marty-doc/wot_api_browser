# gui.impl.lobby.tank_setup.sub_views.deal_base_setup runtime API

- Module: gui.impl.lobby.tank_setup.sub_views.deal_base_setup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:50Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseDealPanel", 
    "BaseSetupSubView", 
    "DealBaseSetupSubView", 
    "TankSetupSoundEvents", 
    "await_callback", 
    "playSound", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.AsyncReturn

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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel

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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel._updateDisabled

- Kind: method
- Signature: (cls, prices, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel", 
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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel", 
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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.removeItem

- Kind: method
- Signature: (cls, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel", 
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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.updateAutoRenewalState

- Kind: method
- Signature: (cls, interactor, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel", 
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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, items, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel", 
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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_BaseSetupSubView__onSlotAction", 
    "_BaseSetupSubView__slotActions", 
    "_BaseSetupSubView__updateTabVisitedState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSlotAction", 
    "_asyncActionLock", 
    "_createFilter", 
    "_createTabsController", 
    "_curSlotID", 
    "_currentTabName", 
    "_filter", 
    "_getSectionContext", 
    "_interactor", 
    "_itemsCache", 
    "_onConfirm", 
    "_onFilterChanged", 
    "_onFilterReset", 
    "_onTabChanged", 
    "_provider", 
    "_removeListeners", 
    "_setTab", 
    "_tabsController", 
    "_updateItemByFilter", 
    "_updateSlots", 
    "_updateTabs", 
    "canQuit", 
    "getInteractor", 
    "onLoading", 
    "onSlotAction", 
    "revertItem", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._BaseSetupSubView__onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._BaseSetupSubView__updateTabVisitedState

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._addSlotAction

- Kind: method
- Signature: (self, actionType, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._createFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._createTabsController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._getSectionContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onConfirm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "skipDialog"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onFilterChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onFilterReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onTabChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._setTab

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateItemByFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.getInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.onLoading

- Kind: method
- Signature: (self, currentSlotID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotID"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotID", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_getDealPanel", 
    "_onAutoRenewalChanged", 
    "_onDealCancelled", 
    "_onDealConfirmed", 
    "_removeListeners", 
    "_updateDealPanel", 
    "canQuit", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/deal_base_setup.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/deal_base_setup.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onAutoRenewalChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/deal_base_setup.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onDealCancelled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/deal_base_setup.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onDealConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/deal_base_setup.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._updateDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/deal_base_setup.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/deal_base_setup.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotID", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/deal_base_setup.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.TankSetupSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACCEPT", 
    "AMMO_SINGLE_MINUS", 
    "AMMO_SINGLE_PLUS", 
    "CONSUMABLES_DEMOUNT", 
    "CONSUMABLES_MOUNT", 
    "EQUIPMENT_BONUS", 
    "EQUIPMENT_DEMOUNT", 
    "EQUIPMENT_DEMOUNT_KIT", 
    "EQUIPMENT_DESTROY", 
    "EQUIPMENT_MOUNT", 
    "EQUIPMENT_SLOT_PREFIX", 
    "EQUIPMENT_SWAP", 
    "INSTRUCTIONS_DEMOUNT", 
    "INSTRUCTIONS_EQUIP_NOT_SUITABLE", 
    "INSTRUCTIONS_MOUNT", 
    "RTPC_SHELLS_PROGRESS_BAR", 
    "SELECT_VIEW", 
    "STATE_PLACE", 
    "STATE_PLACE_ENTER", 
    "STATE_PLACE_GARAGE", 
    "VIEW_ENTER", 
    "VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.wg_async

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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.wg_await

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

- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._BaseSetupSubView__onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._BaseSetupSubView__updateTabVisitedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._addSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._createFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._getSectionContext (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onConfirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onFilterChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onFilterReset (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onTabChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._setTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateItemByFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.getInteractor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.TankSetupSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:50Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 43 relationships.
