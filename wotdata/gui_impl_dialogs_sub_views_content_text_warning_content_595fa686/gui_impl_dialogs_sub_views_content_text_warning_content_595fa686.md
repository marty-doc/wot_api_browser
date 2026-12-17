# gui.impl.dialogs.sub_views.content.text_warning_content runtime API

- Module: gui.impl.dialogs.sub_views.content.text_warning_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:20Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.content.text_warning_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "R", 
    "TextWithWarning", 
    "TextWithWarningViewModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "toString"
  ]
}

### gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning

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
    "_onLoading", 
    "updateText"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning._onLoading

- Kind: method
- Signature: (self, mainText, warningText, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mainText", 
      "warningText"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/text_warning_content.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning.updateText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/text_warning_content.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getMainText", 
    "getWarningText", 
    "setMainText", 
    "setWarningText"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialogs/sub_views/text_with_warning_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel.getMainText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialogs/sub_views/text_with_warning_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel.getWarningText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialogs/sub_views/text_with_warning_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel.setMainText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialogs/sub_views/text_with_warning_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel.setWarningText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/dialogs/sub_views/text_with_warning_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl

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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings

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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings", 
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

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings"
}

### gui.impl.dialogs.sub_views.content.text_warning_content.toString

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_utils.py", 
    "first_line": 17, 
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

- gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel.getMainText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel.getWarningText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel.setMainText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel.setWarningText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarningViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning.updateText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.TextWithWarning — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.content.text_warning_content.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:20Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 33 relationships.
