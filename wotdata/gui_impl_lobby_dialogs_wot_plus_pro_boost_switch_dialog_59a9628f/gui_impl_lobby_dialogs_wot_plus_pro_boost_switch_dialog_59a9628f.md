# gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog runtime API

- Module: gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:34Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseDialog", 
    "ButtonType", 
    "Dict", 
    "MonoDialogTemplateViewModel", 
    "ProBoostSwitchDialog", 
    "R", 
    "WWISE", 
    "_ProBoostSwitchDialogParams", 
    "_ProBoostSwitchDialogVehicleParams", 
    "backport", 
    "json", 
    "namedtuple"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._addButton

- Kind: method
- Signature: (self, monoButton)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "monoButton"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._buildButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "action", 
      "label", 
      "buttonType", 
      "isDisabled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._dumpContentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._dumpResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/base_dialog.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog"
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ButtonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getButtonsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getContentType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getDimmerAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getResourcesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setButtons

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setContent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setDimmerAlpha

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/mono_dialog_template_view_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buildContentParams", 
    "_buildResourcesParams", 
    "_onAction", 
    "_setButtons"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog._buildContentParams

- Kind: method
- Signature: (self, contentParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contentParams"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/pro_boost_switch_dialog.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog._buildResourcesParams

- Kind: method
- Signature: (self, contentParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contentParams"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/pro_boost_switch_dialog.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/pro_boost_switch_dialog.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/wot_plus/pro_boost_switch_dialog.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ProBoostSwitchDialogParams(vehicleFrom, vehicleTo, cooldown, bonusPercentage)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusPercentage", 
    "cooldown", 
    "vehicleFrom", 
    "vehicleTo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams", 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ProBoostSwitchDialogParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams", 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ProBoostSwitchDialogParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams", 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams.bonusPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams.cooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams.vehicleFrom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams.vehicleTo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ProBoostSwitchDialogVehicleParams(vehicleItemImagePath, vehicleName, vehicleTier, vehicleIcon)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "vehicleIcon", 
    "vehicleItemImagePath", 
    "vehicleName", 
    "vehicleTier"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams", 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ProBoostSwitchDialogVehicleParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams", 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ProBoostSwitchDialogVehicleParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams", 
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

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams.vehicleIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams.vehicleItemImagePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams.vehicleTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._addButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._buildButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._dumpContentParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._dumpResourcesParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._onAction (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog._setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.BaseDialog — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ButtonType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getButtonsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getContentType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.getResourcesType (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel.setResources (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.MonoDialogTemplateViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog._buildContentParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog._onAction (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog._setButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog.ProBoostSwitchDialog — INHERITS → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams._asdict (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams._make (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams._replace (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams.bonusPercentage (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams.cooldown (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams.vehicleFrom (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams.vehicleTo (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams._asdict (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams._make (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams — DECLARES_METHOD → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams._replace (Runtime class dictionary)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams.vehicleIcon (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams.vehicleItemImagePath (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams.vehicleName (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams — DECLARES_PROPERTY → gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams.vehicleTier (Runtime property descriptor)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog._ProBoostSwitchDialogVehicleParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog — IMPORTS → WWISE (Runtime module namespace reference)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dialogs.wot_plus.pro_boost_switch_dialog — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:34Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 52 relationships.
