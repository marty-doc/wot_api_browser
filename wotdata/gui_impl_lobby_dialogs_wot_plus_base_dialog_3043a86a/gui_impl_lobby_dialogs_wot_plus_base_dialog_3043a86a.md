# gui.impl.lobby.dialogs.wot_plus.base_dialog runtime API

- Module: gui.impl.lobby.dialogs.wot_plus.base_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:53Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.wot_plus.base_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseDialog", 
    "ButtonType", 
    "CLOSE_DIALOG_ACTIONS", 
    "DialogButtons", 
    "Dict", 
    "FullScreenDialogBaseView", 
    "MonoButtonTemplate", 
    "MonoDialogTemplateViewModel", 
    "R", 
    "ViewSettings"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BACKGROUND_IMAGE", 
    "DEFAULT_DIMMER_ALPHA", 
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addButton", 
    "_buildButton", 
    "_dumpContentParams", 
    "_dumpResourcesParams", 
    "_getEvents", 
    "_onAction", 
    "_onLoading", 
    "_setButtons", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._addButton

- Kind: method
- Signature: (self, monoButton)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._buildButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._dumpContentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._dumpResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.ButtonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM", 
    "PRIMARY", 
    "SECONDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "_FullScreenDialogBaseView__event", 
    "_FullScreenDialogBaseView__result", 
    "_FullScreenDialogBaseView__scope", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_setResult", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getViewModel", 
    "_viewModel", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate._getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTION_CANCEL", 
    "ACTION_CLOSE", 
    "ACTION_CONFIRM", 
    "ACTION_ESCAPE", 
    "ACTION_SECONDARY", 
    "ACTION_SPACE", 
    "_initialize", 
    "getBackgroundImage", 
    "getButtons", 
    "getButtonsType", 
    "getContent", 
    "getContentType", 
    "getDimmerAlpha", 
    "getResources", 
    "getResourcesType", 
    "onAction", 
    "setBackgroundImage", 
    "setButtons", 
    "setContent", 
    "setDimmerAlpha", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getButtonsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getContentType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getDimmerAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getResourcesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setButtons

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setContent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setDimmerAlpha

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings"
}

### gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._addButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._buildButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._dumpContentParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._dumpResourcesParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._onAction (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog._setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.ButtonType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.FullScreenDialogBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate._getViewModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoButtonTemplate — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getButtonsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getContentType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.getResourcesType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel.setResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.MonoDialogTemplateViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.base_dialog.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:07Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 45 relationships.
