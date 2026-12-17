# gui.shared.tooltips.builders runtime API

- Module: gui.shared.tooltips.builders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:45Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### gui.shared.tooltips.builders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ADVANCED_COMPLEX_TOOLTIPS", 
    "AdvancedBuilder", 
    "AdvancedComplexBuilder", 
    "AdvancedDataBuilder", 
    "AdvancedTooltipWindowBuilder", 
    "Any", 
    "BuildersCollection", 
    "ComplexBuilder", 
    "ConditionBuilder", 
    "DISABLED_ITEMS_ID", 
    "DataBuilder", 
    "DefaultFormatBuilder", 
    "ISettingsCore", 
    "LazyBuildersCollection", 
    "OptionalDevice", 
    "SimpleBuilder", 
    "SoftException", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipBuilder", 
    "TooltipWindowBuilder", 
    "_logger", 
    "absolute_import", 
    "advanced", 
    "complex_formatters", 
    "contexts", 
    "dependency", 
    "importlib", 
    "logging"
  ]
}

### gui.shared.tooltips.builders.AdvancedBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_AdvancedBuilder__settingsCore", 
    "_getDisableAnimFlag", 
    "_setDisableAnimFlag"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.TooltipBuilder"
  ]
}

### gui.shared.tooltips.builders.AdvancedBuilder._getDisableAnimFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.AdvancedBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.AdvancedBuilder._setDisableAnimFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.AdvancedBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.AdvancedComplexBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

### gui.shared.tooltips.builders.AdvancedComplexBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.AdvancedComplexBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatType", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.AdvancedComplexBuilder.supportAdvanced

- Kind: method
- Signature: (self, _, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.AdvancedComplexBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.AdvancedDataBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_adProvider", 
    "_buildData", 
    "_condition", 
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

### gui.shared.tooltips.builders.AdvancedDataBuilder._buildData

- Kind: method
- Signature: (self, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.AdvancedDataBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.AdvancedDataBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.AdvancedDataBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatType", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.AdvancedDataBuilder.supportAdvanced

- Kind: method
- Signature: (self, tooltipType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.AdvancedDataBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_adProvider", 
    "_condition", 
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

### gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatType", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder.supportAdvanced

- Kind: method
- Signature: (self, tooltipType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.BuildersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_builders", 
    "addBuilder", 
    "clear", 
    "getBuilder", 
    "linkages", 
    "total"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.builders.BuildersCollection.addBuilder

- Kind: method
- Signature: (self, builder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "builder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.BuildersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.BuildersCollection.getBuilder

- Kind: method
- Signature: (self, tooltipType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.BuildersCollection.linkages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection"
}

### gui.shared.tooltips.builders.BuildersCollection.total

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection"
}

### gui.shared.tooltips.builders.ComplexBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "advanced_ComplexTooltip", 
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

### gui.shared.tooltips.builders.ComplexBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ComplexBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatType", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.ComplexBuilder.supportAdvanced

- Kind: method
- Signature: (self, tooltipType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ComplexBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.ConditionBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_check", 
    "_defaultLinkage", 
    "_format", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

### gui.shared.tooltips.builders.ConditionBuilder._check

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ConditionBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.ConditionBuilder._format

- Kind: method
- Signature: (self, data, formatType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ConditionBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.ConditionBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ConditionBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatType", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.DISABLED_ITEMS_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.tooltips.builders.DataBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.SimpleBuilder"
  ]
}

### gui.shared.tooltips.builders.DataBuilder._buildData

- Kind: method
- Signature: (self, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.DataBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.DataBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.DataBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatType", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.DefaultFormatBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_check"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.ConditionBuilder"
  ]
}

### gui.shared.tooltips.builders.DefaultFormatBuilder._check

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.DefaultFormatBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.ISettingsCore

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

### gui.shared.tooltips.builders.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

### gui.shared.tooltips.builders.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

### gui.shared.tooltips.builders.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

### gui.shared.tooltips.builders.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

### gui.shared.tooltips.builders.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

### gui.shared.tooltips.builders.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore", 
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

### gui.shared.tooltips.builders.LazyBuildersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_load", 
    "clear", 
    "getBuilder"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.BuildersCollection"
  ]
}

### gui.shared.tooltips.builders.LazyBuildersCollection._load

- Kind: method
- Signature: (self, tooltipType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.LazyBuildersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.LazyBuildersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.LazyBuildersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.LazyBuildersCollection.getBuilder

- Kind: method
- Signature: (self, tooltipType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.LazyBuildersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_GUIEmblemID", 
    "_OptionalDevice__isUpgradeable", 
    "_OptionalDevice__isUpgraded", 
    "_compare", 
    "_getShortInfo", 
    "canUseDemountKit", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBonusOverlay", 
    "getDeconstructPrice", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOverlayIconName", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getUpgradePrice", 
    "hasSimilarDevicesInstalled", 
    "isDeluxe", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernized", 
    "isRegular", 
    "isSimilarDevice", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "level", 
    "mayInstall", 
    "mayPurchaseUpgrade", 
    "mayPurchaseUpgradeWithExchange", 
    "mayRemove", 
    "shortDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.RemovableDevice"
  ]
}

### gui.shared.tooltips.builders.OptionalDevice._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.canUseDemountKit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getBonusOverlay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getDeconstructPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getOverlayIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getRemovalPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.getUpgradePrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.hasSimilarDevicesInstalled

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.isDeluxe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.isModernized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isRegular

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isSimilarDevice

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.isTrophy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isUpgradable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isUpgraded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.mayPurchaseUpgrade

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.mayPurchaseUpgradeWithExchange

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.OptionalDevice.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.SimpleBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.TooltipBuilder"
  ]
}

### gui.shared.tooltips.builders.SimpleBuilder.build

- Kind: method
- Signature: (self, stateType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.SimpleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateType", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.shared.tooltips.builders.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.shared.tooltips.builders.TooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_linkage", 
    "_provider", 
    "_tooltipType", 
    "build", 
    "linkage", 
    "provider", 
    "supportAdvanced", 
    "tooltipType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.builders.TooltipBuilder.build

- Kind: method
- Signature: (self, stateType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateType", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders.TooltipBuilder.linkage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder"
}

### gui.shared.tooltips.builders.TooltipBuilder.provider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder"
}

### gui.shared.tooltips.builders.TooltipBuilder.supportAdvanced

- Kind: method
- Signature: (self, tooltipType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.builders.TooltipBuilder.tooltipType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder"
}

### gui.shared.tooltips.builders.TooltipWindowBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

### gui.shared.tooltips.builders.TooltipWindowBuilder.build

- Kind: method
- Signature: (self, formatType, advanced_, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.builders.TooltipWindowBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "formatType", 
      "advanced_"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/builders.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.builders._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.tooltips.builders.AdvancedBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.AdvancedBuilder._getDisableAnimFlag (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.AdvancedBuilder._setDisableAnimFlag (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedBuilder — INHERITS → gui.shared.tooltips.builders.TooltipBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.AdvancedComplexBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.AdvancedComplexBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedComplexBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.AdvancedComplexBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedComplexBuilder — INHERITS → gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.AdvancedDataBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.AdvancedDataBuilder._buildData (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedDataBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.AdvancedDataBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedDataBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.AdvancedDataBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedDataBuilder — INHERITS → gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder — INHERITS → gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.BuildersCollection — DECLARES_METHOD → gui.shared.tooltips.builders.BuildersCollection.addBuilder (Runtime class dictionary)
- gui.shared.tooltips.builders.BuildersCollection — DECLARES_METHOD → gui.shared.tooltips.builders.BuildersCollection.clear (Runtime class dictionary)
- gui.shared.tooltips.builders.BuildersCollection — DECLARES_METHOD → gui.shared.tooltips.builders.BuildersCollection.getBuilder (Runtime class dictionary)
- gui.shared.tooltips.builders.BuildersCollection — DECLARES_PROPERTY → gui.shared.tooltips.builders.BuildersCollection.linkages (Runtime property descriptor)
- gui.shared.tooltips.builders.BuildersCollection — DECLARES_PROPERTY → gui.shared.tooltips.builders.BuildersCollection.total (Runtime property descriptor)
- gui.shared.tooltips.builders.BuildersCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.builders.ComplexBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.ComplexBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.ComplexBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.ComplexBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.ComplexBuilder — INHERITS → gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.ConditionBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.ConditionBuilder._check (Runtime class dictionary)
- gui.shared.tooltips.builders.ConditionBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.ConditionBuilder._format (Runtime class dictionary)
- gui.shared.tooltips.builders.ConditionBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.ConditionBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.ConditionBuilder — INHERITS → gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.DataBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.DataBuilder._buildData (Runtime class dictionary)
- gui.shared.tooltips.builders.DataBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.DataBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.DataBuilder — INHERITS → gui.shared.tooltips.builders.SimpleBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.DefaultFormatBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.DefaultFormatBuilder._check (Runtime class dictionary)
- gui.shared.tooltips.builders.DefaultFormatBuilder — INHERITS → gui.shared.tooltips.builders.ConditionBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.init (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_METHOD → gui.shared.tooltips.builders.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.builders.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.builders.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.builders.ISettingsCore.options (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.builders.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore — DECLARES_PROPERTY → gui.shared.tooltips.builders.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.builders.LazyBuildersCollection — DECLARES_METHOD → gui.shared.tooltips.builders.LazyBuildersCollection._load (Runtime class dictionary)
- gui.shared.tooltips.builders.LazyBuildersCollection — DECLARES_METHOD → gui.shared.tooltips.builders.LazyBuildersCollection.clear (Runtime class dictionary)
- gui.shared.tooltips.builders.LazyBuildersCollection — DECLARES_METHOD → gui.shared.tooltips.builders.LazyBuildersCollection.getBuilder (Runtime class dictionary)
- gui.shared.tooltips.builders.LazyBuildersCollection — INHERITS → gui.shared.tooltips.builders.BuildersCollection (Runtime class __bases__)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice._compare (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice._getShortInfo (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getHighlightType (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getOverlayType (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.isInSetup (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.isInstalled (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.mayInstall (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_METHOD → gui.shared.tooltips.builders.OptionalDevice.mayRemove (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_PROPERTY → gui.shared.tooltips.builders.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_PROPERTY → gui.shared.tooltips.builders.OptionalDevice.isDeluxe (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_PROPERTY → gui.shared.tooltips.builders.OptionalDevice.isModernized (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_PROPERTY → gui.shared.tooltips.builders.OptionalDevice.isRegular (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_PROPERTY → gui.shared.tooltips.builders.OptionalDevice.isTrophy (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_PROPERTY → gui.shared.tooltips.builders.OptionalDevice.isUpgradable (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_PROPERTY → gui.shared.tooltips.builders.OptionalDevice.isUpgraded (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_PROPERTY → gui.shared.tooltips.builders.OptionalDevice.level (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice — DECLARES_PROPERTY → gui.shared.tooltips.builders.OptionalDevice.shortDescription (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice — INHERITS → gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- gui.shared.tooltips.builders.SimpleBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.SimpleBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.SimpleBuilder — INHERITS → gui.shared.tooltips.builders.TooltipBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.tooltips.builders.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.builders.TooltipBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.TooltipBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.TooltipBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.TooltipBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.TooltipBuilder — DECLARES_PROPERTY → gui.shared.tooltips.builders.TooltipBuilder.linkage (Runtime property descriptor)
- gui.shared.tooltips.builders.TooltipBuilder — DECLARES_PROPERTY → gui.shared.tooltips.builders.TooltipBuilder.provider (Runtime property descriptor)
- gui.shared.tooltips.builders.TooltipBuilder — DECLARES_PROPERTY → gui.shared.tooltips.builders.TooltipBuilder.tooltipType (Runtime property descriptor)
- gui.shared.tooltips.builders.TooltipBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.builders.TooltipWindowBuilder — DECLARES_METHOD → gui.shared.tooltips.builders.TooltipWindowBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.TooltipWindowBuilder — INHERITS → gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.tooltips.builders — IMPORTS → gui.shared.tooltips.advanced (Runtime module namespace reference)
- gui.shared.tooltips.builders — IMPORTS → gui.shared.tooltips.complex_formatters (Runtime module namespace reference)
- gui.shared.tooltips.builders — IMPORTS → gui.shared.tooltips.contexts (Runtime module namespace reference)
- gui.shared.tooltips.builders — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.builders — IMPORTS → importlib (Runtime module namespace reference)
- gui.shared.tooltips.builders — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:45Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 108 relationships.
