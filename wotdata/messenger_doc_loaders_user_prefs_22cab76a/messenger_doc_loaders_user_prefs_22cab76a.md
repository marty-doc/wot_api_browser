# messenger.doc_loaders.user_prefs runtime API

- Module: messenger.doc_loaders.user_prefs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:54Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### messenger.doc_loaders.user_prefs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ISettingsCore", 
    "_userProps", 
    "_xml_helpers", 
    "absolute_import", 
    "dependency", 
    "flush", 
    "loadDefault", 
    "loadFromServer", 
    "range", 
    "viewitems"
  ]
}

### messenger.doc_loaders.user_prefs.ISettingsCore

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

### messenger.doc_loaders.user_prefs.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore"
}

### messenger.doc_loaders.user_prefs.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore"
}

### messenger.doc_loaders.user_prefs.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore"
}

### messenger.doc_loaders.user_prefs.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore"
}

### messenger.doc_loaders.user_prefs.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore"
}

### messenger.doc_loaders.user_prefs.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.ISettingsCore", 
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

### messenger.doc_loaders.user_prefs.flush

- Kind: function
- Signature: (messengerSettings, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "messengerSettings", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/user_prefs.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.user_prefs.loadDefault

- Kind: function
- Signature: (xmlCtx, section, messengerSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "messengerSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/user_prefs.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.user_prefs.loadFromServer

- Kind: function
- Signature: (messengerSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messengerSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/user_prefs.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.user_prefs.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### messenger.doc_loaders.user_prefs.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.user_prefs.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.user_prefs.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.user_prefs.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.doc_loaders.user_prefs.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.user_prefs.range"
}

### messenger.doc_loaders.user_prefs.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.user_prefs.range"
}

### messenger.doc_loaders.user_prefs.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.user_prefs.range"
}

### messenger.doc_loaders.user_prefs.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.clear (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.fini (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.init (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_METHOD → messenger.doc_loaders.user_prefs.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_PROPERTY → messenger.doc_loaders.user_prefs.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_PROPERTY → messenger.doc_loaders.user_prefs.ISettingsCore.isReady (Runtime property descriptor)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_PROPERTY → messenger.doc_loaders.user_prefs.ISettingsCore.options (Runtime property descriptor)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_PROPERTY → messenger.doc_loaders.user_prefs.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.doc_loaders.user_prefs.ISettingsCore — DECLARES_PROPERTY → messenger.doc_loaders.user_prefs.ISettingsCore.storages (Runtime property descriptor)
- messenger.doc_loaders.user_prefs.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.user_prefs.range — DECLARES_METHOD → messenger.doc_loaders.user_prefs.range._newrange__getitem_slice (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.range — DECLARES_METHOD → messenger.doc_loaders.user_prefs.range.count (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.range — DECLARES_METHOD → messenger.doc_loaders.user_prefs.range.index (Runtime class dictionary)
- messenger.doc_loaders.user_prefs.range — DECLARES_PROPERTY → messenger.doc_loaders.user_prefs.range.start (Runtime property descriptor)
- messenger.doc_loaders.user_prefs.range — DECLARES_PROPERTY → messenger.doc_loaders.user_prefs.range.step (Runtime property descriptor)
- messenger.doc_loaders.user_prefs.range — DECLARES_PROPERTY → messenger.doc_loaders.user_prefs.range.stop (Runtime property descriptor)
- messenger.doc_loaders.user_prefs.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- messenger.doc_loaders.user_prefs — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.doc_loaders.user_prefs — IMPORTS → messenger.doc_loaders._xml_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:54Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 31 relationships.
