# messenger.gui.Scaleform.view.lobby.LazyChannelWindow runtime API

- Module: messenger.gui.Scaleform.view.lobby.LazyChannelWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:09Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DATA_TYPE", 
    "LazyChannelWindow", 
    "SimpleChannelWindow", 
    "TARGET_ID", 
    "absolute_import", 
    "stored_window"
  ]
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.DATA_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CAROUSEL_WINDOW", 
    "CHANNEL_WINDOW", 
    "RANGE", 
    "UNIQUE_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
  ]
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow._dispose

- Kind: method
- Signature: (window, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "window"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow._populate

- Kind: method
- Signature: (window, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "window"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_SimpleChannelWindow__ce_onChannelInfoUpdated", 
    "_SimpleChannelWindow__ce_onConnectStateChanged", 
    "_SimpleChannelWindow__checkConnectStatus", 
    "_SimpleChannelWindow__setInitialGeometry", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "channelsCtrl", 
    "chat", 
    "getChannelID", 
    "getClientID", 
    "getProtoType", 
    "onFocusIn", 
    "onWindowClose", 
    "onWindowMinimize", 
    "proto", 
    "showFAQWindow"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta"
  ]
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onChannelInfoUpdated

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onConnectStateChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._SimpleChannelWindow__checkConnectStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._SimpleChannelWindow__setInitialGeometry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.chat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.getChannelID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.showFAQWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.TARGET_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.LazyChannelWindow.stored_window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.DATA_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.LazyChannelWindow — INHERITS → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onChannelInfoUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._SimpleChannelWindow__checkConnectStatus (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._SimpleChannelWindow__setInitialGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._onRegisterFlashComponent (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.getChannelID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.getClientID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.getProtoType (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.onFocusIn (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.onWindowClose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.onWindowMinimize (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.showFAQWindow (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow.chat (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.SimpleChannelWindow — INHERITS → messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.TARGET_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.LazyChannelWindow.stored_window — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:09Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
