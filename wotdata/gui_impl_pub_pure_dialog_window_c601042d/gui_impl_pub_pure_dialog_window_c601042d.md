# gui.impl.pub.pure_dialog_window runtime API

- Module: gui.impl.pub.pure_dialog_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:10Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.impl.pub.pure_dialog_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DialogFlags", 
    "DialogPresets", 
    "DialogWindow", 
    "PureDialogWindow", 
    "R", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.pub.pure_dialog_window.DialogFlags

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

### gui.impl.pub.pure_dialog_window.DialogPresets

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

### gui.impl.pub.pure_dialog_window.DialogPresets._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogPresets", 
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

### gui.impl.pub.pure_dialog_window.DialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_DialogWindow__blur", 
    "_DialogWindow__buttonToFocus", 
    "_DialogWindow__event", 
    "_DialogWindow__focusInited", 
    "_DialogWindow__result", 
    "_DialogWindow__scope", 
    "_addButton", 
    "_finalize", 
    "_getButton", 
    "_getResultData", 
    "_initialize", 
    "_onButtonClick", 
    "_onClosed", 
    "_onFocus", 
    "_removeAllButtons", 
    "_setAnimationHighlight", 
    "_setBackgroundImage", 
    "_setButtonEnabled", 
    "_setIconHighlight", 
    "_setPreset", 
    "_setShowSoundId", 
    "bottomContentViewModel", 
    "contentViewModel", 
    "gui", 
    "viewModel", 
    "wait"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.pub.pure_dialog_window.DialogWindow._addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "name", 
      "label", 
      "isFocused", 
      "invalidateAll", 
      "isEnabled", 
      "soundDown", 
      "rawLabel", 
      "tooltipHeader", 
      "tooltipBody"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "False", 
      "False", 
      "True", 
      "", 
      "", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._getButton

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._onButtonClick

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._removeAllButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setAnimationHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setButtonEnabled

- Kind: method
- Signature: (self, buttonName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buttonName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setIconHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setPreset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setShowSoundId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/dialog_window.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.pure_dialog_window.DialogWindow.bottomContentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow.contentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow", 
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

### gui.impl.pub.pure_dialog_window.PureDialogWindow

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

### gui.impl.pub.pure_dialog_window.PureDialogWindow._addArgsOfModel

- Kind: method
- Signature: (arrModel, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow", 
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

### gui.impl.pub.pure_dialog_window.PureDialogWindow._addArgsOfString

- Kind: method
- Signature: (arrModel, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow", 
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

### gui.impl.pub.pure_dialog_window.PureDialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow", 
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

### gui.impl.pub.pure_dialog_window.PureDialogWindow.addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow", 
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

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setBackground

- Kind: method
- Signature: (self, backImg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow", 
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

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setFormattedTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow", 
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

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow", 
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

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.pub.pure_dialog_window.DialogFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.pure_dialog_window.DialogPresets — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogPresets._initialize (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogPresets — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._addButton (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._finalize (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._getButton (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._getResultData (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._initialize (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._onButtonClick (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._onClosed (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._onFocus (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._removeAllButtons (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._setAnimationHighlight (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._setBackgroundImage (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._setButtonEnabled (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._setIconHighlight (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._setPreset (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow._setShowSoundId (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.DialogWindow.wait (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_PROPERTY → gui.impl.pub.pure_dialog_window.DialogWindow.bottomContentViewModel (Runtime property descriptor)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_PROPERTY → gui.impl.pub.pure_dialog_window.DialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.pub.pure_dialog_window.DialogWindow — DECLARES_PROPERTY → gui.impl.pub.pure_dialog_window.DialogWindow.viewModel (Runtime property descriptor)
- gui.impl.pub.pure_dialog_window.DialogWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.pure_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.PureDialogWindow._addArgsOfModel (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.PureDialogWindow._addArgsOfString (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.PureDialogWindow._getResultData (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.PureDialogWindow.addButton (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.PureDialogWindow.setBackground (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.PureDialogWindow.setFormattedTitle (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.PureDialogWindow.setIcon (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow — DECLARES_METHOD → gui.impl.pub.pure_dialog_window.PureDialogWindow.setTitle (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow — INHERITS → gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.pub.pure_dialog_window — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:10Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 33 relationships.
