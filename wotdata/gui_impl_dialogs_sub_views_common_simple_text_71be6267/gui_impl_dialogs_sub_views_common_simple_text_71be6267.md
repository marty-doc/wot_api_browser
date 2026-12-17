# gui.impl.dialogs.sub_views.common.simple_text runtime API

- Module: gui.impl.dialogs.sub_views.common.simple_text
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:18Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.common.simple_text

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ImageSubstitution", 
    "ImageSubstitutionViewModel", 
    "R", 
    "SimpleText", 
    "SimpleTextViewModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "namedtuple", 
    "toString", 
    "typing"
  ]
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ImageSubstitution(resourceID, placeholder, marginTop, marginRight, marginBottom, marginLeft)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marginBottom", 
    "marginLeft", 
    "marginRight", 
    "marginTop", 
    "placeholder", 
    "resourceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImageSubstitution object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImageSubstitution object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.marginBottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.marginLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.marginRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.marginTop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.placeholder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.resourceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getMarginBottom", 
    "getMarginLeft", 
    "getMarginRight", 
    "getMarginTop", 
    "getPath", 
    "getPlaceholder", 
    "setMarginBottom", 
    "setMarginLeft", 
    "setMarginRight", 
    "setMarginTop", 
    "setPath", 
    "setPlaceholder"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getMarginBottom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getMarginLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getMarginRight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getMarginTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getPlaceholder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setMarginBottom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setMarginLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setMarginRight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setMarginTop

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setPlaceholder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/image_substitution_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.SimpleText

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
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

### gui.impl.dialogs.sub_views.common.simple_text.SimpleText._onLoading

- Kind: method
- Signature: (self, text, imageSubstitutions, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.SimpleText", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "imageSubstitutions"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/simple_text.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.SimpleText.updateText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.SimpleText", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/common/simple_text.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getImageSubstitutions", 
    "getImageSubstitutionsType", 
    "getText", 
    "setImageSubstitutions", 
    "setText"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/simple_text_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.getImageSubstitutions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/simple_text_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.getImageSubstitutionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/simple_text_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.getText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/simple_text_view_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.setImageSubstitutions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/simple_text_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.setText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/simple_text_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl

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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewImpl", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewSettings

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

### gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewSettings", 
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

### gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewSettings"
}

### gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewSettings"
}

### gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewSettings"
}

### gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewSettings"
}

### gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.common.simple_text.ViewSettings"
}

### gui.impl.dialogs.sub_views.common.simple_text.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.sub_views.common.simple_text.toString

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

- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getMarginBottom (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getMarginLeft (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getMarginRight (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getMarginTop (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.getPlaceholder (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setMarginBottom (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setMarginLeft (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setMarginRight (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setMarginTop (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel.setPlaceholder (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitutionViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ImageSubstitution — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.getImageSubstitutions (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.getImageSubstitutionsType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.getText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.setImageSubstitutions (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel.setText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleTextViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleText — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.SimpleText._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleText — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.SimpleText.updateText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.SimpleText — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.simple_text.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.simple_text.ViewSettings — DECLARES_METHOD → gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.clear (Runtime class dictionary)
- gui.impl.dialogs.sub_views.common.simple_text.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.flags (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.model (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.common.simple_text.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.common.simple_text.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.common.simple_text — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:18Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 59 relationships.
