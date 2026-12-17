# hints.battle.schemas.maps_training runtime API

- Module: hints.battle.schemas.maps_training
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:15Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### hints.battle.schemas.maps_training

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "CHMHistoryType", 
    "CHMLifecycleType", 
    "CHMVisualType", 
    "ClientHintModel", 
    "ClientHintSchema", 
    "ClientHintSoundModel", 
    "ClientHintSoundSchema", 
    "ClientHintTextModel", 
    "ClientHintTextSchema", 
    "CommonHintPropsModel", 
    "CommonHintPropsSchema", 
    "HMCContextType", 
    "HintType", 
    "ISettingsCore", 
    "MTClientHintModel", 
    "MTClientHintPropsModel", 
    "MTClientHintPropsSchema", 
    "MTClientHintSoundModel", 
    "MTClientHintSoundSchema", 
    "MTClientHintTextModel", 
    "MTClientHintTextSchema", 
    "OnceOnlyHints", 
    "absolute_import", 
    "dependency", 
    "enum", 
    "fields", 
    "hintSchema", 
    "mtHintPropsSchema", 
    "mtHintSoundSchema", 
    "mtHintTextSchema", 
    "time_utils", 
    "typing", 
    "validate", 
    "validateHintTextKey"
  ]
}

### hints.battle.schemas.maps_training.ClientHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createVO", 
    "_formatMessage", 
    "_reprArgs", 
    "_sessionProvider", 
    "canBeShown", 
    "createVO", 
    "history", 
    "lifecycle", 
    "sound", 
    "text", 
    "validate", 
    "visual"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintModel", 
    "py2to3.patched_typing.Generic"
  ]
}

### hints.battle.schemas.maps_training.ClientHintModel._createVO

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintModel._formatMessage

- Kind: method
- Signature: (self, message, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintModel.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "historyStorage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintModel.createVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintModel.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### hints.battle.schemas.maps_training.ClientHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "historySchema", 
    "soundSchema", 
    "textSchema", 
    "visualSchema"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintSchema"
  ]
}

### hints.battle.schemas.maps_training.ClientHintSoundModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_createAliveOnly", 
    "_createFx", 
    "_createNotify", 
    "_reprArgs", 
    "aliveOnly", 
    "createAliveOnly", 
    "createFx", 
    "createNotify", 
    "fx", 
    "notify"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints.battle.schemas.maps_training.ClientHintSoundModel._createAliveOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintSoundModel._createFx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintSoundModel._createNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintSoundModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintSoundModel.createAliveOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintSoundModel.createFx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintSoundModel.createNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintSoundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintSoundSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints.battle.schemas.maps_training.ClientHintTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_createMessage", 
    "_message", 
    "_reprArgs", 
    "highlight", 
    "key", 
    "message", 
    "raw", 
    "template"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints.battle.schemas.maps_training.ClientHintTextModel._createMessage

- Kind: method
- Signature: (raw=, key=, template=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintTextModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "raw", 
      "key", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintTextModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ClientHintTextModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.ClientHintTextModel.message

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ClientHintTextModel"
}

### hints.battle.schemas.maps_training.ClientHintTextSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints.battle.schemas.maps_training.CommonHintPropsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_reprArgs", 
    "_uniqueName", 
    "component", 
    "name", 
    "priority", 
    "scope", 
    "skipOverlay", 
    "unique", 
    "uniqueName"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesModel"
  ]
}

### hints.battle.schemas.maps_training.CommonHintPropsModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.CommonHintPropsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.CommonHintPropsModel.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.CommonHintPropsModel"
}

### hints.battle.schemas.maps_training.CommonHintPropsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesSchema"
  ]
}

### hints.battle.schemas.maps_training.HintType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GOAL", 
    "HINT", 
    "TIMER_GREEN", 
    "TIMER_RED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### hints.battle.schemas.maps_training.ISettingsCore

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

### hints.battle.schemas.maps_training.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

### hints.battle.schemas.maps_training.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

### hints.battle.schemas.maps_training.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

### hints.battle.schemas.maps_training.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

### hints.battle.schemas.maps_training.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore"
}

### hints.battle.schemas.maps_training.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.ISettingsCore", 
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

### hints.battle.schemas.maps_training.MTClientHintModel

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
    "_createVO"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

### hints.battle.schemas.maps_training.MTClientHintModel._createVO

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/maps_training.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.MTClientHintPropsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_reprArgs", 
    "hintType"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintPropsModel"
  ]
}

### hints.battle.schemas.maps_training.MTClientHintPropsModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintPropsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/maps_training.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.MTClientHintPropsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintPropsSchema"
  ]
}

### hints.battle.schemas.maps_training.MTClientHintSoundModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createNotify", 
    "_reprArgs", 
    "notifyNewbie"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintSoundModel"
  ]
}

### hints.battle.schemas.maps_training.MTClientHintSoundModel._createNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintSoundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/maps_training.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.MTClientHintSoundModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintSoundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/maps_training.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.MTClientHintSoundSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintSoundSchema"
  ]
}

### hints.battle.schemas.maps_training.MTClientHintTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_message2", 
    "_reprArgs", 
    "key2", 
    "message2"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintTextModel"
  ]
}

### hints.battle.schemas.maps_training.MTClientHintTextModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintTextModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/maps_training.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.maps_training.MTClientHintTextModel.message2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.maps_training.MTClientHintTextModel"
}

### hints.battle.schemas.maps_training.MTClientHintTextSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintTextSchema"
  ]
}

### hints.battle.schemas.maps_training.OnceOnlyHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### hints.battle.schemas.maps_training.mtHintPropsSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints.battle.schemas.maps_training.MTClientHintPropsSchema"
}

### hints.battle.schemas.maps_training.validateHintTextKey

- Kind: function
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 282, 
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

- hints.battle.schemas.maps_training.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintModel._createVO (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintModel._formatMessage (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintModel.canBeShown (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintModel.createVO (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintModel.validate (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintModel — INHERITS → hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintModel — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintSchema — INHERITS → hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintSoundModel._createAliveOnly (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintSoundModel._createFx (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintSoundModel._createNotify (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintSoundModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintSoundModel.createAliveOnly (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintSoundModel.createFx (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintSoundModel.createNotify (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintSoundModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintSoundSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintTextModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintTextModel._createMessage (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintTextModel — DECLARES_METHOD → hints.battle.schemas.maps_training.ClientHintTextModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.ClientHintTextModel — DECLARES_PROPERTY → hints.battle.schemas.maps_training.ClientHintTextModel.message (Runtime property descriptor)
- hints.battle.schemas.maps_training.ClientHintTextModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.maps_training.ClientHintTextSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.maps_training.CommonHintPropsModel — DECLARES_METHOD → hints.battle.schemas.maps_training.CommonHintPropsModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.CommonHintPropsModel — DECLARES_PROPERTY → hints.battle.schemas.maps_training.CommonHintPropsModel.uniqueName (Runtime property descriptor)
- hints.battle.schemas.maps_training.CommonHintPropsModel — INHERITS → dict2model.extensions.battle_type.BattleTypesModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.CommonHintPropsSchema — INHERITS → dict2model.extensions.battle_type.BattleTypesSchema (Runtime class __bases__)
- hints.battle.schemas.maps_training.HintType — INHERITS → __builtin__.str (Runtime class __bases__)
- hints.battle.schemas.maps_training.HintType — INHERITS → enum.Enum (Runtime class __bases__)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.applySetting (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.applySettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.applyStorages (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.clear (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.clearStorages (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.confirmChanges (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.fini (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.getApplyMethod (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.getSetting (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.init (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.isSettingChanged (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.packSettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.previewSetting (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.revertSettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_METHOD → hints.battle.schemas.maps_training.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_PROPERTY → hints.battle.schemas.maps_training.ISettingsCore.interfaceScale (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_PROPERTY → hints.battle.schemas.maps_training.ISettingsCore.isReady (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_PROPERTY → hints.battle.schemas.maps_training.ISettingsCore.options (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_PROPERTY → hints.battle.schemas.maps_training.ISettingsCore.serverSettings (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore — DECLARES_PROPERTY → hints.battle.schemas.maps_training.ISettingsCore.storages (Runtime property descriptor)
- hints.battle.schemas.maps_training.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintModel — DECLARES_METHOD → hints.battle.schemas.maps_training.MTClientHintModel._createVO (Runtime class dictionary)
- hints.battle.schemas.maps_training.MTClientHintModel — INHERITS → hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintPropsModel — DECLARES_METHOD → hints.battle.schemas.maps_training.MTClientHintPropsModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.MTClientHintPropsModel — INHERITS → hints_common.battle.schemas.base.CommonHintPropsModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintPropsSchema — INHERITS → hints_common.battle.schemas.base.CommonHintPropsSchema (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.maps_training.MTClientHintSoundModel._createNotify (Runtime class dictionary)
- hints.battle.schemas.maps_training.MTClientHintSoundModel — DECLARES_METHOD → hints.battle.schemas.maps_training.MTClientHintSoundModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.MTClientHintSoundModel — INHERITS → hints.battle.schemas.base.ClientHintSoundModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintSoundSchema — INHERITS → hints.battle.schemas.base.ClientHintSoundSchema (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintTextModel — DECLARES_METHOD → hints.battle.schemas.maps_training.MTClientHintTextModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.maps_training.MTClientHintTextModel — DECLARES_PROPERTY → hints.battle.schemas.maps_training.MTClientHintTextModel.message2 (Runtime property descriptor)
- hints.battle.schemas.maps_training.MTClientHintTextModel — INHERITS → hints.battle.schemas.base.ClientHintTextModel (Runtime class __bases__)
- hints.battle.schemas.maps_training.MTClientHintTextSchema — INHERITS → hints.battle.schemas.base.ClientHintTextSchema (Runtime class __bases__)
- hints.battle.schemas.maps_training.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- hints.battle.schemas.maps_training — EXPOSES_RUNTIME_INSTANCE → hints.battle.schemas.maps_training.MTClientHintPropsSchema (Instance found in module global namespace)
- hints.battle.schemas.maps_training — IMPORTS → dict2model.fields (Runtime module namespace reference)
- hints.battle.schemas.maps_training — IMPORTS → dict2model.validate (Runtime module namespace reference)
- hints.battle.schemas.maps_training — IMPORTS → enum (Runtime module namespace reference)
- hints.battle.schemas.maps_training — IMPORTS → helpers.dependency (Runtime module namespace reference)
- hints.battle.schemas.maps_training — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- hints.battle.schemas.maps_training — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:15Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 72 relationships.
