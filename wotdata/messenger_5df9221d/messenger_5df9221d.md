# messenger runtime API

- Module: messenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:50Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### messenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "MessengerEntry", 
    "MessengerSettings", 
    "SoftException", 
    "absolute_import", 
    "doc_loaders", 
    "error", 
    "ext", 
    "formatters", 
    "g_settings", 
    "gui", 
    "inject", 
    "m_constants", 
    "m_settings", 
    "normalizeGroupId", 
    "proto", 
    "storage", 
    "typing", 
    "unicode_from_utf8"
  ]
}

### messenger.MessengerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_MessengerSettings__accs_onSettingsChanged", 
    "_MessengerSettings__colorsSchemes", 
    "_MessengerSettings__defaultUserPrefsSnapshot", 
    "_MessengerSettings__eManager", 
    "_MessengerSettings__isUserPrefsInited", 
    "_MessengerSettings__messageFormatters", 
    "battle", 
    "fini", 
    "getColorScheme", 
    "htmlTemplates", 
    "init", 
    "lobby", 
    "msgTemplates", 
    "onColorsSchemesUpdated", 
    "onUserPreferencesUpdated", 
    "resetBattleReceiverIfNeed", 
    "resetUserPreferences", 
    "saveUserPreferences", 
    "server", 
    "settingsCore", 
    "update", 
    "userPrefs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.MessengerSettings._MessengerSettings__accs_onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerSettings.getColorScheme

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerSettings.resetBattleReceiverIfNeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerSettings.resetUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerSettings.saveUserPreferences

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.MessengerSettings.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.SoftException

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

### messenger.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### messenger.normalizeGroupId

- Kind: function
- Signature: (itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "utf8str", 
      "unicodeNormalForm"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "NFKC"
    ], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 161, 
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

- messenger.MessengerSettings — DECLARES_METHOD → messenger.MessengerSettings._MessengerSettings__accs_onSettingsChanged (Runtime class dictionary)
- messenger.MessengerSettings — DECLARES_METHOD → messenger.MessengerSettings.fini (Runtime class dictionary)
- messenger.MessengerSettings — DECLARES_METHOD → messenger.MessengerSettings.getColorScheme (Runtime class dictionary)
- messenger.MessengerSettings — DECLARES_METHOD → messenger.MessengerSettings.init (Runtime class dictionary)
- messenger.MessengerSettings — DECLARES_METHOD → messenger.MessengerSettings.resetBattleReceiverIfNeed (Runtime class dictionary)
- messenger.MessengerSettings — DECLARES_METHOD → messenger.MessengerSettings.resetUserPreferences (Runtime class dictionary)
- messenger.MessengerSettings — DECLARES_METHOD → messenger.MessengerSettings.saveUserPreferences (Runtime class dictionary)
- messenger.MessengerSettings — DECLARES_METHOD → messenger.MessengerSettings.update (Runtime class dictionary)
- messenger.MessengerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.error — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- messenger — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)
- messenger — IMPORTS → messenger.doc_loaders (Runtime module namespace reference)
- messenger — IMPORTS → messenger.ext (Runtime module namespace reference)
- messenger — IMPORTS → messenger.formatters (Runtime module namespace reference)
- messenger — IMPORTS → messenger.gui (Runtime module namespace reference)
- messenger — IMPORTS → messenger.inject (Runtime module namespace reference)
- messenger — IMPORTS → messenger.m_constants (Runtime module namespace reference)
- messenger — IMPORTS → messenger.m_settings (Runtime module namespace reference)
- messenger — IMPORTS → messenger.proto (Runtime module namespace reference)
- messenger — IMPORTS → messenger.storage (Runtime module namespace reference)
- messenger — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:50Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 22 relationships.
