# gui.impl.dialogs.sub_views.icon.multiple_icons_set runtime API

- Module: gui.impl.dialogs.sub_views.icon.multiple_icons_set
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:22Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.icon.multiple_icons_set

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IconPositionLogicEnum", 
    "IconSetData", 
    "IconViewModel", 
    "ImageSubstitutionViewModel", 
    "MultipleIconsSet", 
    "MultipleIconsSetViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "_addIconResIdsToViewModelArray", 
    "_addLayersResIdsToViewModelArray", 
    "_populateImageSubstitutionModel", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconPositionLogicEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOTTOMALIGNMENT", 
    "CENTREDANDTHROUGHCONTENT", 
    "MOVECONTENTBELOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

IconSetData(iconRes, label, imageSubstitutions)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconRes", 
    "imageSubstitutions", 
    "label"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new IconSetData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new IconSetData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.iconRes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.imageSubstitutions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIconLabelType", 
    "getPath", 
    "iconLabel", 
    "setPath"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/icon_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.getIconLabelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/icon_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/icon_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.iconLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.setPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/icon_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel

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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginBottom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginRight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getPlaceholder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginBottom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginRight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginTop

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setPlaceholder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet._onLoading

- Kind: method
- Signature: (self, iconResIDList, backgroundResIDList, overlayResIDList, iconPositionLogic, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "iconResIDList", 
      "backgroundResIDList", 
      "overlayResIDList", 
      "iconPositionLogic"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/icon/multiple_icons_set.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBackgrounds", 
    "getBackgroundsType", 
    "getIconPositionLogic", 
    "getIcons", 
    "getIconsType", 
    "getOverlays", 
    "getOverlaysType", 
    "setBackgrounds", 
    "setIconPositionLogic", 
    "setIcons", 
    "setOverlays"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getBackgroundsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIconPositionLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIconsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getOverlays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getOverlaysType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setBackgrounds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setIconPositionLogic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setIcons

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setOverlays

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/multiple_icons_set_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl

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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings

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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings", 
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

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings"
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set._addIconResIdsToViewModelArray

- Kind: function
- Signature: (source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "source", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/icon/multiple_icons_set.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set._addLayersResIdsToViewModelArray

- Kind: function
- Signature: (source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "source", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/icon/multiple_icons_set.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.multiple_icons_set._populateImageSubstitutionModel

- Kind: function
- Signature: (substitution)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "substitution"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/icon/multiple_icons_set.py", 
    "first_line": 22, 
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

- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconPositionLogicEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.iconRes (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.imageSubstitutions (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData.label (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconSetData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.getIconLabelType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.getPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.setPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel.iconLabel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.IconViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginBottom (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginLeft (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginRight (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getMarginTop (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.getPlaceholder (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginBottom (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginLeft (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginRight (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setMarginTop (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setPath (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel.setPlaceholder (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ImageSubstitutionViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getBackgrounds (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getBackgroundsType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIconPositionLogic (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIcons (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getIconsType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getOverlays (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.getOverlaysType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setBackgrounds (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setIconPositionLogic (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setIcons (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel.setOverlays (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSetViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.clear (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.flags (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.model (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.multiple_icons_set — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:22Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 68 relationships.
