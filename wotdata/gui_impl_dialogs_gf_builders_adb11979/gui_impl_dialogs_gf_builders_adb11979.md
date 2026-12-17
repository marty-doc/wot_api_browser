# gui.impl.dialogs.gf_builders runtime API

- Module: gui.impl.dialogs.gf_builders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:15Z
- Symbols: 130
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.gf_builders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "AcceleratedCrewTrainingDialogBuilder", 
    "AlertBuilder", 
    "BaseDialogBuilder", 
    "BuilderDialogTemplateView", 
    "ButtonPresenter", 
    "ButtonType", 
    "CancelButton", 
    "ConfirmButton", 
    "ConfirmCancelDescriptionDialogBuilder", 
    "ConfirmCancelDialogBuilder", 
    "ConfirmCancelWarningDialogBuilder", 
    "DEFAULT_DIMMER_ALPHA", 
    "DefaultDialogPlaceHolders", 
    "DialogButtons", 
    "DialogTemplateView", 
    "ErrorAlertBuilder", 
    "FullScreenDialogWindowWrapper", 
    "IconPositionLogicEnum", 
    "IconSet", 
    "ImageSubstitution", 
    "InfoDialogBuilder", 
    "ItemIcons", 
    "MoneyBalance", 
    "PassiveXPDialogBuilder", 
    "PyResAccessor", 
    "R", 
    "ResDialogBuilder", 
    "SimpleTextContent", 
    "SimpleTextTitle", 
    "TextWithWarning", 
    "WarningDialogBuilder", 
    "WindowLayer", 
    "absolute_import", 
    "toString", 
    "typing"
  ]
}

### gui.impl.dialogs.gf_builders.AcceleratedCrewTrainingDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.AlertBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setButtonLabel"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.AlertBuilder.setButtonLabel

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.AlertBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_BaseDialogBuilder__backgroundID", 
    "_BaseDialogBuilder__buttons", 
    "_BaseDialogBuilder__description", 
    "_BaseDialogBuilder__dimmerAlpha", 
    "_BaseDialogBuilder__displayFlags", 
    "_BaseDialogBuilder__doBlur", 
    "_BaseDialogBuilder__icon", 
    "_BaseDialogBuilder__layer", 
    "_BaseDialogBuilder__layoutID", 
    "_BaseDialogBuilder__selectedButtonID", 
    "_BaseDialogBuilder__title", 
    "_BaseDialogBuilder__uniqueID", 
    "_extendTemplate", 
    "addButton", 
    "build", 
    "buildView", 
    "getButton", 
    "setBackground", 
    "setBlur", 
    "setDescription", 
    "setDimmerAlpha", 
    "setDisplayFlags", 
    "setFocusedButtonID", 
    "setIcon", 
    "setLayer", 
    "setLayoutID", 
    "setTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder._extendTemplate

- Kind: method
- Signature: (self, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.addButton

- Kind: method
- Signature: (self, buttonSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.build

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.buildView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.getButton

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setBackground

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setBlur

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDescription

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDimmerAlpha

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDisplayFlags

- Kind: method
- Signature: (self, *displayFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setFocusedButtonID

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "mainIcon", 
      "backgrounds", 
      "overlays", 
      "layoutID", 
      "iconPositionLogic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "centredAndThroughContent"
    ], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setLayoutID

- Kind: method
- Signature: (self, layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BaseDialogBuilder.setTitle

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BaseDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.BuilderDialogTemplateView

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
    "_closeClickHandler"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.dialogs.gf_builders.BuilderDialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.BuilderDialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ButtonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ButtonPresenter__tooltip", 
    "_getViewModel", 
    "_viewModel", 
    "buttonID", 
    "buttonType", 
    "dispose", 
    "initialize", 
    "isBackportTooltip", 
    "isDisabled", 
    "label", 
    "tooltipFactory", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.gf_builders.ButtonPresenter._getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_button.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.buttonID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.buttonType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_button.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_button.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.isBackportTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.tooltipFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

### gui.impl.dialogs.gf_builders.ButtonPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ButtonPresenter"
}

### gui.impl.dialogs.gf_builders.ButtonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "GHOST", 
    "MAIN", 
    "PRIMARY", 
    "PRIMARY_GREEN", 
    "PRIMARY_RED", 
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

### gui.impl.dialogs.gf_builders.CancelButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.dialogs.gf_builders.ConfirmButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ConfirmCancelDescriptionDialogBuilder__descriptionMsg", 
    "_extendTemplate", 
    "setDescriptionMsg"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder._extendTemplate

- Kind: method
- Signature: (self, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder.setDescriptionMsg

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "setCancelButtonLabel", 
    "setConfirmButtonLabel"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder.setCancelButtonLabel

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder.setConfirmButtonLabel

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ConfirmCancelWarningDialogBuilder__descriptionMsg", 
    "_ConfirmCancelWarningDialogBuilder__warningMsg", 
    "_extendTemplate", 
    "setDescription", 
    "setDescriptionMsg", 
    "setWarningMsg"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder._extendTemplate

- Kind: method
- Signature: (self, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setDescription

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setDescriptionMsg

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setWarningMsg

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.DEFAULT_DIMMER_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONTENT", 
    "FOOTER", 
    "ICON", 
    "TITLE", 
    "TOP_RIGHT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/default_dialog_place_holders.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.DialogButtons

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

### gui.impl.dialogs.gf_builders.DialogTemplateView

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

### gui.impl.dialogs.gf_builders.DialogTemplateView._buttonClickHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.addButton

- Kind: method
- Signature: (self, buttonPresenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.clearDisplayFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.dialogUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.DialogTemplateView.getButton

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.getSubView

- Kind: method
- Signature: (self, placeHolderName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.removeBackgroundDimmer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.setBackgroundDimmerAlpha

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.setBackgroundImagePath

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.setDisplayFlags

- Kind: method
- Signature: (self, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.setFocusedIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.setSubView

- Kind: method
- Signature: (self, placeHolderName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView", 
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

### gui.impl.dialogs.gf_builders.DialogTemplateView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.DialogTemplateView"
}

### gui.impl.dialogs.gf_builders.ErrorAlertBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.gf_builders.AlertBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.createIfNotExist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "layoutID", 
      "wrappedViewClass", 
      "parent"
    ], 
    "code_flags": 79, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.IconPositionLogicEnum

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

### gui.impl.dialogs.gf_builders.IconSet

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
    "_itemsCache"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet"
  ]
}

### gui.impl.dialogs.gf_builders.ImageSubstitution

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

### gui.impl.dialogs.gf_builders.ImageSubstitution._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution", 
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

### gui.impl.dialogs.gf_builders.ImageSubstitution._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImageSubstitution object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution", 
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

### gui.impl.dialogs.gf_builders.ImageSubstitution._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImageSubstitution object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution", 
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

### gui.impl.dialogs.gf_builders.ImageSubstitution.marginBottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

### gui.impl.dialogs.gf_builders.ImageSubstitution.marginLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

### gui.impl.dialogs.gf_builders.ImageSubstitution.marginRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

### gui.impl.dialogs.gf_builders.ImageSubstitution.marginTop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

### gui.impl.dialogs.gf_builders.ImageSubstitution.placeholder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

### gui.impl.dialogs.gf_builders.ImageSubstitution.resourceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.ImageSubstitution"
}

### gui.impl.dialogs.gf_builders.InfoDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.ItemIcons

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
    "_itemsCache"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet"
  ]
}

### gui.impl.dialogs.gf_builders.MoneyBalance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_MoneyBalance__WGMAvailableTooltipFactory", 
    "_MoneyBalance__WGMNotAvailableTooltipFactory", 
    "_MoneyBalance__setStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_currenciesList", 
    "_finalize", 
    "_initTooltips", 
    "_itemsCache", 
    "_moneyChangeHandler", 
    "_onLoading", 
    "_stats", 
    "_tooltips", 
    "_updateModel", 
    "_wallet", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory

- Kind: method
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory

- Kind: method
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__setStats

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.MoneyBalance._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.MoneyBalance._initTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.MoneyBalance._moneyChangeHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.MoneyBalance._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.gf_builders.MoneyBalance._updateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.MoneyBalance.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.MoneyBalance.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.gf_builders.MoneyBalance"
}

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PassiveXPDialogBuilder__descriptionMsg", 
    "_PassiveXPDialogBuilder__iconFrom", 
    "_PassiveXPDialogBuilder__iconTo", 
    "_PassiveXPDialogBuilder__vehsCD", 
    "_extendTemplate", 
    "setDescriptionMsg", 
    "setMessageIconFrom", 
    "setMessageIconTo", 
    "setVehiclesCD"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder._extendTemplate

- Kind: method
- Signature: (self, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setDescriptionMsg

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setMessageIconFrom

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setMessageIconTo

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setVehiclesCD

- Kind: method
- Signature: (self, vehsCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehsCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.PyResAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.impl.dialogs.gf_builders.PyResAccessor.dyn

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dyn(*args, **kwargs)\nOverloaded function.\n\n1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nReturn the child node named `attr` (str) or indexed `attr` (int),\nwithout raising if it doesn't exist - check the result's validity\n(bool(node)) before using it.\n\n2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nReturn the child node named/indexed `attr`, or `default` (or the\n'invalid' node if `default` is None) when no such child exists.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.gf_builders.PyResAccessor.exists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "exists(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node has an actual resource attached (not just a folder).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.gf_builders.PyResAccessor.isValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isValid(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node is a valid, currently available resource (same as bool()).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.gf_builders.PyResAccessor.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: _wulf.ResAccessor) -> list\n\nReturn a list of (name, ResAccessor) tuples for every currently\navailable direct child.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.gf_builders.PyResAccessor.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: _wulf.ResAccessor) -> list\n\nReturn the list of this node's direct child names.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.gf_builders.PyResAccessor.length

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "length(self: _wulf.ResAccessor) -> int\n\nReturn the number of direct children of this node (same as len()).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.gf_builders.PyResAccessor.num

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "num(*args, **kwargs)\nOverloaded function.\n\n1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nAlias for dyn(attr) - access a child whose name is a digit-prefixed\n(e.g. numeric) key.\n\n2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nAlias for dyn(attr, default) - access a child whose name is a\ndigit-prefixed (e.g. numeric) key, with a fallback default.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.gf_builders.PyResAccessor.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: _wulf.ResAccessor) -> list\n\nReturn a list of ResAccessor for every currently available direct child.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.gf_builders.ResDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ResDialogBuilder__showBalance", 
    "_extendTemplate", 
    "setMessagesAndButtons", 
    "setShowBalance"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.ResDialogBuilder._extendTemplate

- Kind: method
- Signature: (self, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ResDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ResDialogBuilder.setMessagesAndButtons

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ResDialogBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "buttons", 
      "focusedButtonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:_wulf.ResAccessor>", 
      "submit"
    ], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.ResDialogBuilder.setShowBalance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.ResDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.gf_builders.SimpleTextContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

### gui.impl.dialogs.gf_builders.SimpleTextTitle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

### gui.impl.dialogs.gf_builders.TextWithWarning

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

### gui.impl.dialogs.gf_builders.TextWithWarning._onLoading

- Kind: method
- Signature: (self, mainText, warningText, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.TextWithWarning", 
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

### gui.impl.dialogs.gf_builders.TextWithWarning.updateText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.gf_builders.TextWithWarning", 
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

### gui.impl.dialogs.gf_builders.WarningDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder"
  ]
}

### gui.impl.dialogs.gf_builders.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.dialogs.gf_builders.toString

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

- gui.impl.dialogs.gf_builders.AcceleratedCrewTrainingDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.AlertBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.AlertBuilder.setButtonLabel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.AlertBuilder — INHERITS → gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.addButton (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.build (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.buildView (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.getButton (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setBackground (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setBlur (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDescription (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setFocusedButtonID (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setIcon (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setLayer (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setLayoutID (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BaseDialogBuilder.setTitle (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BaseDialogBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.BuilderDialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.BuilderDialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.BuilderDialogTemplateView — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ButtonPresenter._getViewModel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ButtonPresenter.dispose (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ButtonPresenter.initialize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ButtonPresenter.buttonID (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ButtonPresenter.buttonType (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ButtonPresenter.isBackportTooltip (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ButtonPresenter.isDisabled (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ButtonPresenter.label (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ButtonPresenter.tooltipFactory (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ButtonPresenter.viewModel (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ButtonPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ButtonType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.CancelButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ConfirmButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder.setDescriptionMsg (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelDescriptionDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder.setCancelButtonLabel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder.setConfirmButtonLabel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setDescription (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setDescriptionMsg (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder.setWarningMsg (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ConfirmCancelWarningDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders._initialize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DefaultDialogPlaceHolders — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_METHOD → gui.impl.dialogs.gf_builders.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.DialogTemplateView — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.DialogTemplateView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ErrorAlertBuilder — INHERITS → gui.impl.dialogs.gf_builders.AlertBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.FullScreenDialogWindowWrapper — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.IconPositionLogicEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.IconSet — INHERITS → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.ImageSubstitution — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.InfoDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ItemIcons — INHERITS → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.gf_builders.MoneyBalance._MoneyBalance__setStats (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.gf_builders.MoneyBalance._finalize (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.gf_builders.MoneyBalance._initTooltips (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.gf_builders.MoneyBalance._moneyChangeHandler (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.gf_builders.MoneyBalance._onLoading (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.gf_builders.MoneyBalance._updateModel (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.gf_builders.MoneyBalance.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.MoneyBalance — DECLARES_PROPERTY → gui.impl.dialogs.gf_builders.MoneyBalance.viewModel (Runtime property descriptor)
- gui.impl.dialogs.gf_builders.MoneyBalance — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setDescriptionMsg (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setMessageIconFrom (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setMessageIconTo (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder.setVehiclesCD (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PassiveXPDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PyResAccessor.dyn (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PyResAccessor.exists (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PyResAccessor.isValid (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PyResAccessor.items (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PyResAccessor.keys (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PyResAccessor.length (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PyResAccessor.num (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.gf_builders.PyResAccessor.values (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.PyResAccessor — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.ResDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ResDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ResDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ResDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ResDialogBuilder — DECLARES_METHOD → gui.impl.dialogs.gf_builders.ResDialogBuilder.setShowBalance (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.ResDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.SimpleTextContent — INHERITS → gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.SimpleTextTitle — INHERITS → gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.TextWithWarning — DECLARES_METHOD → gui.impl.dialogs.gf_builders.TextWithWarning._onLoading (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.TextWithWarning — DECLARES_METHOD → gui.impl.dialogs.gf_builders.TextWithWarning.updateText (Runtime class dictionary)
- gui.impl.dialogs.gf_builders.TextWithWarning — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.WarningDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.ConfirmCancelDialogBuilder (Runtime class __bases__)
- gui.impl.dialogs.gf_builders.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.gf_builders — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:15Z | runtime_introspection | Read-only REPL inventory: 130 symbols and 128 relationships.
