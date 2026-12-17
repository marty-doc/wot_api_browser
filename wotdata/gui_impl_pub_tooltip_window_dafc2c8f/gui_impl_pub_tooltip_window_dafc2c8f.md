# gui.impl.pub.tooltip_window runtime API

- Module: gui.impl.pub.tooltip_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:11Z
- Symbols: 142
- Resources: 0

## Runtime symbols

### gui.impl.pub.tooltip_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AdvancedAnimatedTooltipContent", 
    "AdvancedAnimatedTooltipContentModel", 
    "AdvancedToolTipWindow", 
    "AdvancedTooltipContent", 
    "AdvancedTooltipContentModel", 
    "IGuiLoader", 
    "ISettingsCore", 
    "PositionAnchor", 
    "R", 
    "SimpleToolTipWindow", 
    "SimpleTooltipContent", 
    "SimpleTooltipContentModel", 
    "ToolTipWindow", 
    "View", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowView", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent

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
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent._onLoading

- Kind: method
- Signature: (self, header, body, animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "header", 
      "body", 
      "animation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent"
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getAnimation", 
    "getBody", 
    "getHeader", 
    "setAnimation", 
    "setBody", 
    "setHeader"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_animated_tooltip_content_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.getAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_animated_tooltip_content_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.getBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_animated_tooltip_content_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_animated_tooltip_content_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.setAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_animated_tooltip_content_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.setBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_animated_tooltip_content_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.setHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_animated_tooltip_content_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedToolTipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.tooltip_window.ToolTipWindow"
  ]
}

### gui.impl.pub.tooltip_window.AdvancedTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AdvancedTooltipContent__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDisableAnimFlag", 
    "_onLoading", 
    "_setDisableAnimFlag", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.pub.tooltip_window.AdvancedTooltipContent._getDisableAnimFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedTooltipContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedTooltipContent._onLoading

- Kind: method
- Signature: (self, normalContent, advancedContent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedTooltipContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "normalContent", 
      "advancedContent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedTooltipContent._setDisableAnimFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedTooltipContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedTooltipContent"
}

### gui.impl.pub.tooltip_window.AdvancedTooltipContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getShowAnim", 
    "setShowAnim"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.tooltip_window.AdvancedTooltipContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_tooltip_content_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedTooltipContentModel.getShowAnim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_tooltip_content_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.AdvancedTooltipContentModel.setShowAnim

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.AdvancedTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/advanced_tooltip_content_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.tooltip_window.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader"
}

### gui.impl.pub.tooltip_window.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader"
}

### gui.impl.pub.tooltip_window.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader"
}

### gui.impl.pub.tooltip_window.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader"
}

### gui.impl.pub.tooltip_window.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader"
}

### gui.impl.pub.tooltip_window.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader"
}

### gui.impl.pub.tooltip_window.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader"
}

### gui.impl.pub.tooltip_window.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader"
}

### gui.impl.pub.tooltip_window.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.IGuiLoader"
}

### gui.impl.pub.tooltip_window.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.tooltip_window.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore"
}

### gui.impl.pub.tooltip_window.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore"
}

### gui.impl.pub.tooltip_window.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore"
}

### gui.impl.pub.tooltip_window.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore"
}

### gui.impl.pub.tooltip_window.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore"
}

### gui.impl.pub.tooltip_window.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.PositionAnchor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BOTTOM", 
    "LEFT", 
    "RIGHT", 
    "TOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.tooltip_window.SimpleToolTipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_SimpleToolTipWindow__gui", 
    "makeString"
  ], 
  "bases": [
    "gui.impl.pub.tooltip_window.ToolTipWindow"
  ]
}

### gui.impl.pub.tooltip_window.SimpleToolTipWindow.makeString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleToolTipWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContent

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
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.pub.tooltip_window.SimpleTooltipContent._onLoading

- Kind: method
- Signature: (self, header, body, note, alert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "header", 
      "body", 
      "note", 
      "alert"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContent"
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getAlert", 
    "getBody", 
    "getHeader", 
    "getNote", 
    "setAlert", 
    "setBody", 
    "setHeader", 
    "setNote"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_tooltip_content_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel.getAlert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_tooltip_content_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel.getBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_tooltip_content_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_tooltip_content_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel.getNote

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContentModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_tooltip_content_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel.setAlert

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_tooltip_content_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel.setBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_tooltip_content_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel.setHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_tooltip_content_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.SimpleTooltipContentModel.setNote

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.SimpleTooltipContentModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/simple_tooltip_content_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ToolTipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.pub.tooltip_window.ToolTipWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ToolTipWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.ToolTipWindow.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ToolTipWindow", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__args", 
    "_View__eventManager", 
    "_View__isFocused", 
    "_View__isShown", 
    "_View__kwargs", 
    "_View__showingStatus", 
    "_View__soundExtension", 
    "_View__viewModel", 
    "_View__viewStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cOnViewEventReceived", 
    "_cReady", 
    "_cShowingStatusChanged", 
    "_cViewStatusChanged", 
    "_finalize", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "_swapStates", 
    "addChild", 
    "canBeClosed", 
    "checkViewFlags", 
    "createContextMenu", 
    "createPopOver", 
    "createToolTip", 
    "destroy", 
    "destroyWindow", 
    "getChild", 
    "getChildView", 
    "getParentView", 
    "getParentWindow", 
    "getViewModel", 
    "getWindow", 
    "hide", 
    "isFocused", 
    "layer", 
    "layoutID", 
    "load", 
    "onFocusChanged", 
    "onShowingStatusChanged", 
    "onStatusChanged", 
    "removeChild", 
    "setChildView", 
    "sharedLayoutID", 
    "show", 
    "showingStatus", 
    "soundManager", 
    "uniqueID", 
    "viewFlags", 
    "viewStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.pub.tooltip_window.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.pub.tooltip_window.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.pub.tooltip_window.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.pub.tooltip_window.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "childId", 
      "view", 
      "loadImmediately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "childId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.View"
}

### gui.impl.pub.tooltip_window.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.View"
}

### gui.impl.pub.tooltip_window.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.View"
}

### gui.impl.pub.tooltip_window.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "childId", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resourceID", 
      "view", 
      "chFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.View"
}

### gui.impl.pub.tooltip_window.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.View"
}

### gui.impl.pub.tooltip_window.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.View"
}

### gui.impl.pub.tooltip_window.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.View"
}

### gui.impl.pub.tooltip_window.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.View"
}

### gui.impl.pub.tooltip_window.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.View"
}

### gui.impl.pub.tooltip_window.ViewSettings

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

### gui.impl.pub.tooltip_window.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.ViewSettings", 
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

### gui.impl.pub.tooltip_window.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.tooltip_window.ViewSettings"
}

### gui.impl.pub.tooltip_window.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.tooltip_window.ViewSettings"
}

### gui.impl.pub.tooltip_window.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.tooltip_window.ViewSettings"
}

### gui.impl.pub.tooltip_window.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.ViewSettings"
}

### gui.impl.pub.tooltip_window.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.tooltip_window.ViewSettings"
}

### gui.impl.pub.tooltip_window.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.tooltip_window.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.pub.tooltip_window.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.WindowImpl", 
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
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.WindowImpl", 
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
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.WindowImpl"
}

### gui.impl.pub.tooltip_window.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.tooltip_window.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.tooltip_window.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.WindowImpl"
}

### gui.impl.pub.tooltip_window.WindowView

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
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.pub.tooltip_window.WindowView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.tooltip_window.WindowView"
}

### gui.impl.pub.tooltip_window.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel._initialize (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.getAnimation (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.getBody (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.getHeader (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.setAnimation (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.setBody (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel.setHeader (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.pub.tooltip_window.AdvancedAnimatedTooltipContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.tooltip_window.AdvancedToolTipWindow — INHERITS → gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub.tooltip_window.AdvancedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedTooltipContentModel._initialize (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedTooltipContentModel.getShowAnim (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedTooltipContentModel.setShowAnim (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedTooltipContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.tooltip_window.AdvancedTooltipContent — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedTooltipContent._getDisableAnimFlag (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedTooltipContent — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedTooltipContent — DECLARES_METHOD → gui.impl.pub.tooltip_window.AdvancedTooltipContent._setDisableAnimFlag (Runtime class dictionary)
- gui.impl.pub.tooltip_window.AdvancedTooltipContent — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.AdvancedTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.pub.tooltip_window.AdvancedTooltipContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_METHOD → gui.impl.pub.tooltip_window.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_METHOD → gui.impl.pub.tooltip_window.IGuiLoader.init (Runtime class dictionary)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.pub.tooltip_window.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.pub.tooltip_window.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.init (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_METHOD → gui.impl.pub.tooltip_window.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ISettingsCore.options (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ISettingsCore — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.tooltip_window.PositionAnchor — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.tooltip_window.SimpleToolTipWindow — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleToolTipWindow.makeString (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleToolTipWindow — INHERITS → gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContentModel._initialize (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContentModel.getAlert (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContentModel.getBody (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContentModel.getHeader (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContentModel.getNote (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContentModel.setAlert (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContentModel.setBody (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContentModel.setHeader (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContentModel.setNote (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContentModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.tooltip_window.SimpleTooltipContent — DECLARES_METHOD → gui.impl.pub.tooltip_window.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.pub.tooltip_window.SimpleTooltipContent — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.pub.tooltip_window.SimpleTooltipContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.tooltip_window.ToolTipWindow — DECLARES_METHOD → gui.impl.pub.tooltip_window.ToolTipWindow._onReady (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ToolTipWindow — DECLARES_METHOD → gui.impl.pub.tooltip_window.ToolTipWindow.move (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ToolTipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.tooltip_window.ViewSettings — DECLARES_METHOD → gui.impl.pub.tooltip_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.tooltip_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.tooltip_window.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._cFini (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._cInit (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._cReady (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._finalize (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._initialize (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._onFocus (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._onHidden (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._onLoaded (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._onLoading (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._onReady (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._onShown (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View._swapStates (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.addChild (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.canBeClosed (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.checkViewFlags (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.createContextMenu (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.createPopOver (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.createToolTip (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.destroy (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.destroyWindow (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.getChild (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.getChildView (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.getParentView (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.getParentWindow (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.getViewModel (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.getWindow (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.hide (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.load (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.removeChild (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.setChildView (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_METHOD → gui.impl.pub.tooltip_window.View.show (Runtime class dictionary)
- gui.impl.pub.tooltip_window.View — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.View.isFocused (Runtime property descriptor)
- gui.impl.pub.tooltip_window.View — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.View.layer (Runtime property descriptor)
- gui.impl.pub.tooltip_window.View — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.View.layoutID (Runtime property descriptor)
- gui.impl.pub.tooltip_window.View — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.tooltip_window.View — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.View.showingStatus (Runtime property descriptor)
- gui.impl.pub.tooltip_window.View — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.View.soundManager (Runtime property descriptor)
- gui.impl.pub.tooltip_window.View — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.View.uniqueID (Runtime property descriptor)
- gui.impl.pub.tooltip_window.View — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.View.viewFlags (Runtime property descriptor)
- gui.impl.pub.tooltip_window.View — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.View.viewStatus (Runtime property descriptor)
- gui.impl.pub.tooltip_window.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.tooltip_window.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.tooltip_window.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.tooltip_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.tooltip_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.pub.tooltip_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.tooltip_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.tooltip_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.tooltip_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.tooltip_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.tooltip_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.pub.tooltip_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.tooltip_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.pub.tooltip_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.tooltip_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.pub.tooltip_window.WindowImpl — DECLARES_METHOD → gui.impl.pub.tooltip_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.pub.tooltip_window.WindowImpl — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.pub.tooltip_window.WindowImpl — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.pub.tooltip_window.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.tooltip_window.WindowView — DECLARES_PROPERTY → gui.impl.pub.tooltip_window.WindowView.viewModel (Runtime property descriptor)
- gui.impl.pub.tooltip_window.WindowView — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.tooltip_window.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.tooltip_window — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.tooltip_window — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:11Z | runtime_introspection | Read-only REPL inventory: 142 symbols and 144 relationships.
