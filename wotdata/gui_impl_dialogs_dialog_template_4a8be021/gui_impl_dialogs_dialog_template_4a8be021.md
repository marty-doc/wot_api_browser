# gui.impl.dialogs.dialog_template runtime API

- Module: gui.impl.dialogs.dialog_template
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:13Z
- Symbols: 89
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.dialog_template

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseFocusPresenter", 
    "DEFAULT_DIMMER_ALPHA", 
    "DialogButtons", 
    "DialogTemplateFocusingSystem", 
    "DialogTemplatePlaceHolderViewModel", 
    "DialogTemplateView", 
    "DialogTemplateViewModel", 
    "FullScreenDialogBaseView", 
    "IAppLoader", 
    "R", 
    "ViewSettings", 
    "ViewStatus", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.dialogs.dialog_template.BaseFocusPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "focusElementCount", 
    "updateFocusIndex"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.dialog_template.BaseFocusPresenter.updateFocusIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.BaseFocusPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DEFAULT_DIMMER_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.dialogs.dialog_template.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_DialogTemplateFocusingSystem__buttonFocusing", 
    "_DialogTemplateFocusingSystem__currentFocusIndex", 
    "_DialogTemplateFocusingSystem__dialogTemplateViewModel", 
    "_DialogTemplateFocusingSystem__indexShifting", 
    "_DialogTemplateFocusingSystem__isStarted", 
    "_DialogTemplateFocusingSystem__maxIndex", 
    "_DialogTemplateFocusingSystem__next", 
    "_DialogTemplateFocusingSystem__presenters", 
    "_DialogTemplateFocusingSystem__setFocus", 
    "_DialogTemplateFocusingSystem__tabPressHandler", 
    "addFocusPresenter", 
    "dispose", 
    "setFocusingIndex", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__next

- Kind: method
- Signature: (self, backwards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "backwards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__setFocus

- Kind: method
- Signature: (self, presenter, globalIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "presenter", 
      "globalIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__tabPressHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.addFocusPresenter

- Kind: method
- Signature: (self, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presenter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.setFocusingIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getPlaceHolder", 
    "getResourceID", 
    "setPlaceHolder", 
    "setResourceID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_place_holder_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.getPlaceHolder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_place_holder_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.getResourceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_place_holder_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.setPlaceHolder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_place_holder_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.setResourceID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_place_holder_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_DialogTemplateView__appLoader", 
    "_DialogTemplateView__buttonPresenters", 
    "_DialogTemplateView__focusingSystem", 
    "_DialogTemplateView__uniqueID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buttonClickHandler", 
    "_closeClickHandler", 
    "_finalize", 
    "_onLoaded", 
    "_onLoading", 
    "_subViews", 
    "addButton", 
    "clearDisplayFlags", 
    "createToolTipContent", 
    "dialogUniqueID", 
    "getButton", 
    "getSubView", 
    "removeBackgroundDimmer", 
    "setBackgroundDimmerAlpha", 
    "setBackgroundImagePath", 
    "setDisplayFlags", 
    "setFocusedIndex", 
    "setSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._buttonClickHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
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
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.addButton

- Kind: method
- Signature: (self, buttonPresenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonPresenter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.clearDisplayFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.dialogUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.getButton

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.getSubView

- Kind: method
- Signature: (self, placeHolderName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placeHolderName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.removeBackgroundDimmer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setBackgroundDimmerAlpha

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alpha"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setBackgroundImagePath

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setDisplayFlags

- Kind: method
- Signature: (self, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setFocusedIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.setSubView

- Kind: method
- Signature: (self, placeHolderName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "placeHolderName", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateView"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT", 
    "ESCAPE", 
    "_initialize", 
    "focus", 
    "getBackground", 
    "getButtons", 
    "getButtonsType", 
    "getDimmerAlpha", 
    "getDisplayFlags", 
    "getDisplayFlagsType", 
    "getFocusType", 
    "getPlaceHolders", 
    "getPlaceHoldersType", 
    "onButtonClicked", 
    "onCloseClicked", 
    "setBackground", 
    "setButtons", 
    "setDimmerAlpha", 
    "setDisplayFlags", 
    "setPlaceHolders"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.focus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel"
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getButtonsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDimmerAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDisplayFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDisplayFlagsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getFocusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getPlaceHolders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getPlaceHoldersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setBackground

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setButtons

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setDimmerAlpha

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setDisplayFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setPlaceHolders

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.DialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.FullScreenDialogBaseView.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.FullScreenDialogBaseView", 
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

### gui.impl.dialogs.dialog_template.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.dialog_template.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template.ViewSettings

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

### gui.impl.dialogs.dialog_template.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings", 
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

### gui.impl.dialogs.dialog_template.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.dialog_template.ViewSettings"
}

### gui.impl.dialogs.dialog_template.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.dialogs.dialog_template.BaseFocusPresenter — DECLARES_METHOD → gui.impl.dialogs.dialog_template.BaseFocusPresenter.updateFocusIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.BaseFocusPresenter — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__next (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__setFocus (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__tabPressHandler (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.addFocusPresenter (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.dispose (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.setFocusingIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem.start (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateFocusingSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.getPlaceHolder (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.getResourceID (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.setPlaceHolder (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel.setResourceID (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplatePlaceHolderViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getBackground (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getButtons (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getButtonsType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getDisplayFlagsType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getFocusType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getPlaceHolders (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.getPlaceHoldersType (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setBackground (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.setPlaceHolders (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template.DialogTemplateViewModel.focus (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.DialogTemplateViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.DialogTemplateView — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.DialogTemplateView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.dialogs.dialog_template.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.FullScreenDialogBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.fini (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.init (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.ViewSettings — DECLARES_METHOD → gui.impl.dialogs.dialog_template.ViewSettings.clear (Runtime class dictionary)
- gui.impl.dialogs.dialog_template.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template.ViewSettings.flags (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template.ViewSettings.model (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.dialogs.dialog_template.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.dialog_template.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.dialog_template — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:13Z | runtime_introspection | Read-only REPL inventory: 89 symbols and 89 relationships.
