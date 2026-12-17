# account_helpers.settings_core.SettingsCache runtime API

- Module: account_helpers.settings_core.SettingsCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:26Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### account_helpers.settings_core.SettingsCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Event", 
    "ISettingsCache", 
    "IntSettingsRequester", 
    "SettingsCache", 
    "VERSION", 
    "absolute_import", 
    "adisp_async", 
    "g_clientUpdateManager"
  ]
}

### account_helpers.settings_core.SettingsCache.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### account_helpers.settings_core.SettingsCache.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache"
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCache.ISettingsCache"
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_IntSettingsRequester__SETTINGS", 
    "_addIntSettings", 
    "_delIntSettings", 
    "_requestCache", 
    "_response", 
    "clear", 
    "delSettings", 
    "getCacheValue", 
    "getSetting", 
    "isSynced", 
    "request", 
    "setSetting", 
    "setSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester._addIntSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester._delIntSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester._requestCache

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester._response

- Kind: method
- Signature: (self, resID, value, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resID", 
      "value", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/IntSettingsRequester.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/IntSettingsRequester.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester.delSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/IntSettingsRequester.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/IntSettingsRequester.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester.getSetting

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/IntSettingsRequester.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/IntSettingsRequester.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester.setSetting

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/IntSettingsRequester.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.SettingsCache.IntSettingsRequester.setSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.IntSettingsRequester", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/IntSettingsRequester.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SettingsCache__invalidateData", 
    "_onResync", 
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.account_helpers.settings_core.ISettingsCache"
  ]
}

### account_helpers.settings_core.SettingsCache.SettingsCache._SettingsCache__invalidateData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache._onResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/SettingsCache.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache"
}

### account_helpers.settings_core.SettingsCache.SettingsCache.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.SettingsCache.SettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCache.SettingsCache"
}

### account_helpers.settings_core.SettingsCache.VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.settings_core.SettingsCache.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.SettingsCache.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.settings_core.SettingsCache.Event — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.Event.clear (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.clear (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.delSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.fini (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.getSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.getVersion (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.init (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.isSynced (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.setSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.setVersion (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.ISettingsCache.update (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_PROPERTY → account_helpers.settings_core.SettingsCache.ISettingsCache.settings (Runtime property descriptor)
- account_helpers.settings_core.SettingsCache.ISettingsCache — DECLARES_PROPERTY → account_helpers.settings_core.SettingsCache.ISettingsCache.waitForSync (Runtime property descriptor)
- account_helpers.settings_core.SettingsCache.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester._addIntSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester._delIntSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester._requestCache (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester._response (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester.clear (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester.delSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester.getCacheValue (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester.getSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester.isSynced (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester.request (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester.setSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.IntSettingsRequester.setSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.IntSettingsRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache._SettingsCache__invalidateData (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache._onResync (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.clear (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.delSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.fini (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.getSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.getVersion (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.init (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.isSynced (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.setSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.setVersion (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_METHOD → account_helpers.settings_core.SettingsCache.SettingsCache.update (Runtime class dictionary)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_PROPERTY → account_helpers.settings_core.SettingsCache.SettingsCache.settings (Runtime property descriptor)
- account_helpers.settings_core.SettingsCache.SettingsCache — DECLARES_PROPERTY → account_helpers.settings_core.SettingsCache.SettingsCache.waitForSync (Runtime property descriptor)
- account_helpers.settings_core.SettingsCache.SettingsCache — INHERITS → skeletons.account_helpers.settings_core.ISettingsCache (Runtime class __bases__)
- account_helpers.settings_core.SettingsCache — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:26Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 48 relationships.
