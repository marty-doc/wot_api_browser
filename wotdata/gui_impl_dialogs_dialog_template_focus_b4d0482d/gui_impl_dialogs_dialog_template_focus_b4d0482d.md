# gui.impl.dialogs.dialog_template_focus runtime API

- Module: gui.impl.dialogs.dialog_template_focus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:14Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.dialog_template_focus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseFocusPresenter", 
    "ButtonFocusingHandler", 
    "DialogBaseFocusViewModel", 
    "DialogFocusViewModel", 
    "DialogTemplateFocusingSystem", 
    "ViewImpl", 
    "absolute_import", 
    "clampFocusIndex", 
    "typing"
  ]
}

### gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter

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

### gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter.updateFocusIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter", 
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

### gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ButtonFocusingHandler__dialogTemplateViewModel", 
    "dispose", 
    "focusElementCount", 
    "updateFocusIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.focusElementCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler"
}

### gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.updateFocusIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getFocusedIndex", 
    "setFocusedIndex"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_base_focus_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel.getFocusedIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_base_focus_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel.setFocusedIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_base_focus_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT_FOCUSED_INDEX", 
    "NOT_FOCUSED_INDEX", 
    "_initialize", 
    "onTabPressed"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_base_focus_view_model.DialogBaseFocusViewModel"
  ]
}

### gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_focus_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem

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

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__next

- Kind: method
- Signature: (self, backwards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem", 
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

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__setFocus

- Kind: method
- Signature: (self, presenter, globalIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem", 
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

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__tabPressHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem", 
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

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.addFocusPresenter

- Kind: method
- Signature: (self, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem", 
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

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem", 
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

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.setFocusingIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem", 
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

### gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl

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

### gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_focus.ViewImpl", 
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

### gui.impl.dialogs.dialog_template_focus.clampFocusIndex

- Kind: function
- Signature: (value, topLimit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "topLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_focus.py", 
    "first_line": 14, 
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

- gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter.updateFocusIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.BaseFocusPresenter — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.dispose (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.updateFocusIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler.focusElementCount (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_focus.ButtonFocusingHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel.getFocusedIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel.setFocusedIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogBaseFocusViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogFocusViewModel — INHERITS → gui.impl.gen.view_models.views.dialogs.dialog_base_focus_view_model.DialogBaseFocusViewModel (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__next (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__setFocus (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem._DialogTemplateFocusingSystem__tabPressHandler (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.addFocusPresenter (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.dispose (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.setFocusingIndex (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem.start (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.DialogTemplateFocusingSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.dialog_template_focus.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_focus — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:14Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 38 relationships.
