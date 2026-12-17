# gui.login.Preferences runtime API

- Module: gui.login.Preferences
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:35Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.login.Preferences

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_URL", 
    "BigWorld", 
    "GUI_SETTINGS", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "Preferences", 
    "Settings", 
    "_LOG_PERSONAL_DATA", 
    "_crypt", 
    "_decrypt", 
    "constants", 
    "json"
  ]
}

### gui.login.Preferences.AUTO_LOGIN_QUERY_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.login.Preferences.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.login.Preferences.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.login.Preferences.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.login.Preferences.Preferences

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Preferences__invalidateSettingsSanity", 
    "_Preferences__readOldPreferencesFormat", 
    "writeLoginInfo"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.login.Preferences.Preferences._Preferences__invalidateSettingsSanity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Preferences.Preferences", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Preferences.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Preferences.Preferences._Preferences__readOldPreferencesFormat

- Kind: method
- Signature: (self, loginInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Preferences.Preferences", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loginInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Preferences.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Preferences.Preferences.writeLoginInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Preferences.Preferences", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Preferences.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Preferences._LOG_PERSONAL_DATA

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Preferences.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.login.Preferences._crypt

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Preferences.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Preferences._decrypt

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Preferences.py", 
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

- gui.login.Preferences.Preferences — DECLARES_METHOD → gui.login.Preferences.Preferences._Preferences__invalidateSettingsSanity (Runtime class dictionary)
- gui.login.Preferences.Preferences — DECLARES_METHOD → gui.login.Preferences.Preferences._Preferences__readOldPreferencesFormat (Runtime class dictionary)
- gui.login.Preferences.Preferences — DECLARES_METHOD → gui.login.Preferences.Preferences.writeLoginInfo (Runtime class dictionary)
- gui.login.Preferences.Preferences — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.login.Preferences — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.Preferences — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.login.Preferences — IMPORTS → Settings (Runtime module namespace reference)
- gui.login.Preferences — IMPORTS → constants (Runtime module namespace reference)
- gui.login.Preferences — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:35Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
