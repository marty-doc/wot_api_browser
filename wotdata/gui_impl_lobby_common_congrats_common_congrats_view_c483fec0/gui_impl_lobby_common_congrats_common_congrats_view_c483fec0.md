# gui.impl.lobby.common.congrats.common_congrats_view runtime API

- Module: gui.impl.lobby.common.congrats.common_congrats_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:19Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.congrats.common_congrats_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CachedBlur", 
    "CommonCongratsViewModel", 
    "CongratsWindow", 
    "LobbyWindow", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "_CommonCongratsView", 
    "_logger", 
    "logging"
  ]
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rectId", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur"
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur"
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rectId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getBackLbl", 
    "getBackground", 
    "getConfirmLbl", 
    "getDescription", 
    "getImage", 
    "getImageAlt", 
    "getNeedReset", 
    "getTitle", 
    "onBackClick", 
    "onCloseClick", 
    "onConfirmClick", 
    "setBackLbl", 
    "setBackground", 
    "setConfirmLbl", 
    "setDescription", 
    "setImage", 
    "setImageAlt", 
    "setNeedReset", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getBackLbl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getConfirmLbl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getImageAlt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getNeedReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setBackLbl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setBackground

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setConfirmLbl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setImageAlt

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setNeedReset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/congrats/common_congrats_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.CongratsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parent", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings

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

### gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings", 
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

### gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings"
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings"
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings"
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings"
}

### gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings"
}

### gui.impl.lobby.common.congrats.common_congrats_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CommonCongratsView__addListeners", 
    "_CommonCongratsView__destroyWindow", 
    "_CommonCongratsView__onBack", 
    "_CommonCongratsView__onClose", 
    "_CommonCongratsView__onConfirm", 
    "_CommonCongratsView__removeListeners", 
    "_CommonCongratsView__updateVM", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/congrats/common_congrats_view.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/congrats/common_congrats_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__onBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/congrats/common_congrats_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/congrats/common_congrats_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__onConfirm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/congrats/common_congrats_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/congrats/common_congrats_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__updateVM

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/congrats/common_congrats_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/congrats/common_congrats_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/congrats/common_congrats_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView"
}

### gui.impl.lobby.common.congrats.common_congrats_view._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.common.congrats.common_congrats_view.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getBackLbl (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getBackground (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getConfirmLbl (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getImage (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getImageAlt (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getNeedReset (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setBackLbl (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setBackground (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setConfirmLbl (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setImage (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setImageAlt (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setNeedReset (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.CommonCongratsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view.CongratsWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow.getInstances (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.common.congrats.common_congrats_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__addListeners (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__destroyWindow (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__onBack (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__onClose (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__onConfirm (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._CommonCongratsView__updateVM (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._finalize (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_METHOD → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView._initialize (Runtime class dictionary)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — DECLARES_PROPERTY → gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.congrats.common_congrats_view._CommonCongratsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.congrats.common_congrats_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.congrats.common_congrats_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:19Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 71 relationships.
