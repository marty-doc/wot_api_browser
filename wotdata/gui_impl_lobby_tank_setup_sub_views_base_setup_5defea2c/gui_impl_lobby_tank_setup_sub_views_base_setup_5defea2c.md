# gui.impl.lobby.tank_setup.sub_views.base_setup runtime API

- Module: gui.impl.lobby.tank_setup.sub_views.base_setup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:48Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.sub_views.base_setup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseSetupSubView", 
    "BaseSubModelView", 
    "BaseVehSectionContext", 
    "IItemsCache", 
    "TankSetupAsyncCommandLock", 
    "_logger", 
    "await_callback", 
    "dependency", 
    "logging", 
    "playSectionSelectSound", 
    "typing", 
    "wg_async"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.AsyncReturn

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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView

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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._BaseSetupSubView__onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._BaseSetupSubView__updateTabVisitedState

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._addSlotAction

- Kind: method
- Signature: (self, actionType, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._createFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._createTabsController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._getSectionContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onConfirm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onFilterChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onFilterReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onTabChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._setTab

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateItemByFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.getInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.onLoading

- Kind: method
- Signature: (self, currentSlotID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView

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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BaseVehSectionContext__slotID", 
    "slotID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext.slotID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext"
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache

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

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TankSetupAsyncCommandLock__inProcess", 
    "_lock", 
    "_unlock", 
    "isLocked", 
    "tryAsyncCommand", 
    "tryAsyncCommandWithCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock._lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock._unlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.tryAsyncCommand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock", 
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

### gui.impl.lobby.tank_setup.sub_views.base_setup._logger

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

### gui.impl.lobby.tank_setup.sub_views.base_setup.await_callback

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

### gui.impl.lobby.tank_setup.sub_views.base_setup.playSectionSelectSound

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.sub_views.base_setup.wg_async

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.sub_views.base_setup.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._BaseSetupSubView__onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._BaseSetupSubView__updateTabVisitedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._addSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._createFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._getSectionContext (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onConfirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onFilterChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onFilterReset (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onTabChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._setTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateItemByFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.getInteractor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext.slotID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock._lock (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock._unlock (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.tryAsyncCommand (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.sub_views.base_setup — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.sub_views.base_setup — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.sub_views.base_setup — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:48Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 54 relationships.
