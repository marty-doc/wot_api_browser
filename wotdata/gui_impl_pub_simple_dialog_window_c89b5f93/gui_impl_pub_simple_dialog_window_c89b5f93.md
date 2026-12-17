# gui.impl.pub.simple_dialog_window runtime API

- Module: gui.impl.pub.simple_dialog_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:10Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.pub.simple_dialog_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DialogContent", 
    "DialogFlags", 
    "DialogPresets", 
    "PureDialogWindow", 
    "R", 
    "SimpleDialogWindow", 
    "SimpleDialogWindowModel", 
    "ViewSettings", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.pub.simple_dialog_window.DialogContent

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
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.pub.simple_dialog_window.DialogFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TOP_FULLSCREEN_WINDOW", 
    "TOP_WINDOW", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.simple_dialog_window.DialogPresets

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "BUY_BATTLE_PASS", 
    "CUSTOMIZATION_INSTALL_BOUND", 
    "DEFAULT", 
    "ERROR", 
    "INFO", 
    "MAPS_BLACKLIST", 
    "QUIT_GAME", 
    "TROPHY_DEVICE_UPGRADE", 
    "WARNING", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.simple_dialog_window.DialogPresets._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.DialogPresets", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/dialog_presets.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_addArgsOfModel", 
    "_addArgsOfString", 
    "_getResultData", 
    "addButton", 
    "setBackground", 
    "setFormattedTitle", 
    "setIcon", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow"
  ]
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow._addArgsOfModel

- Kind: method
- Signature: (arrModel, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arrModel", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow._addArgsOfString

- Kind: method
- Signature: (arrModel, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arrModel", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "name", 
      "label", 
      "isFocused", 
      "invalidateAll", 
      "soundDown", 
      "rawLabel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.setBackground

- Kind: method
- Signature: (self, backImg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "backImg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.setFormattedTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formattedTitle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.setIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.setTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "title", 
      "args", 
      "fmtArgs", 
      "namedFmtArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/pub/pure_dialog_window.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "contentViewModel", 
    "setFormattedMessage", 
    "setMessage"
  ], 
  "bases": [
    "gui.impl.pub.pure_dialog_window.PureDialogWindow"
  ]
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindow.contentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindow"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindow.setFormattedMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formattedMessage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/simple_dialog_window.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindow.setMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindow", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "message", 
      "args", 
      "fmtArgs", 
      "namedFmtArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/pub/simple_dialog_window.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getFormattedMessage", 
    "getIsMessageFmtArgsNamed", 
    "getMessage", 
    "getMessageArgs", 
    "getMessageFmtArgs", 
    "setFormattedMessage", 
    "setIsMessageFmtArgsNamed", 
    "setMessage", 
    "setMessageArgs", 
    "setMessageFmtArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getFormattedMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getIsMessageFmtArgsNamed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessageArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessageFmtArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setFormattedMessage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setIsMessageFmtArgsNamed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessageArgs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessageFmtArgs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_dialog_window_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.simple_dialog_window.ViewSettings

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

### gui.impl.pub.simple_dialog_window.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings", 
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

### gui.impl.pub.simple_dialog_window.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

### gui.impl.pub.simple_dialog_window.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

### gui.impl.pub.simple_dialog_window.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

### gui.impl.pub.simple_dialog_window.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

### gui.impl.pub.simple_dialog_window.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.pub.simple_dialog_window.DialogContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.DialogFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.DialogPresets — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.DialogPresets._initialize (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.DialogPresets — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.PureDialogWindow._addArgsOfModel (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.PureDialogWindow._addArgsOfString (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.PureDialogWindow._getResultData (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.PureDialogWindow.addButton (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.PureDialogWindow.setBackground (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.PureDialogWindow.setFormattedTitle (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.PureDialogWindow.setIcon (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.PureDialogWindow.setTitle (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow — INHERITS → gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel._initialize (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getFormattedMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getIsMessageFmtArgsNamed (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessageArgs (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessageFmtArgs (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setFormattedMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setIsMessageFmtArgsNamed (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessageArgs (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessageFmtArgs (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindow.setFormattedMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindow — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.SimpleDialogWindow.setMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindow — DECLARES_PROPERTY → gui.impl.pub.simple_dialog_window.SimpleDialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindow — INHERITS → gui.impl.pub.pure_dialog_window.PureDialogWindow (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.ViewSettings — DECLARES_METHOD → gui.impl.pub.simple_dialog_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.simple_dialog_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.simple_dialog_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.simple_dialog_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.simple_dialog_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.simple_dialog_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:10Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 37 relationships.
