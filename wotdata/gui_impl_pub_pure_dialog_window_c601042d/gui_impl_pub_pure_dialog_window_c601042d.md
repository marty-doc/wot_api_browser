# gui.impl.pub.pure_dialog_window runtime API

- Module: gui.impl.pub.pure_dialog_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:15Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.impl.pub.pure_dialog_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 5, 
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
  "attribute_count": 15, 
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
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogPresets"
}

### gui.impl.pub.pure_dialog_window.DialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._getButton

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._onButtonClick

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._removeAllButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setAnimationHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setButtonEnabled

- Kind: method
- Signature: (self, buttonName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setIconHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setPreset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setShowSoundId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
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
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow._addArgsOfString

- Kind: method
- Signature: (arrModel, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setBackground

- Kind: method
- Signature: (self, backImg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setFormattedTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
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

- 2026-12-13T12:25:15Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 33 relationships.
