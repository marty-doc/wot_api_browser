# web.web_client_api.request.settings runtime API

- Module: web.web_client_api.request.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:36Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### web.web_client_api.request.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ILimitedUIController", 
    "LUI_RULES", 
    "SettingsWebApiMixin", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "helpers", 
    "w2c"
  ]
}

### web.web_client_api.request.settings.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.request.settings.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.settings.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.settings.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.settings.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

### web.web_client_api.request.settings.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

### web.web_client_api.request.settings.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

### web.web_client_api.request.settings.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.settings.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

### web.web_client_api.request.settings.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.settings.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.settings.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.settings.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.settings.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.settings.ILimitedUIController"
}

### web.web_client_api.request.settings.SettingsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MODE_HIDE_COUNTERS", 
    "_SettingsWebApiMixin__limitedUIController", 
    "getSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.settings.SettingsWebApiMixin.getSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.settings.SettingsWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.request.settings.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.request.settings.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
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

- web.web_client_api.request.settings.ILimitedUIController — DECLARES_METHOD → web.web_client_api.request.settings.ILimitedUIController.completeAllRules (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_METHOD → web.web_client_api.request.settings.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_METHOD → web.web_client_api.request.settings.ILimitedUIController.completeRule (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_METHOD → web.web_client_api.request.settings.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_METHOD → web.web_client_api.request.settings.ILimitedUIController.startObserve (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_METHOD → web.web_client_api.request.settings.ILimitedUIController.startObserves (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_METHOD → web.web_client_api.request.settings.ILimitedUIController.stopObserve (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_METHOD → web.web_client_api.request.settings.ILimitedUIController.stopObserves (Runtime class dictionary)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_PROPERTY → web.web_client_api.request.settings.ILimitedUIController.configVersion (Runtime property descriptor)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_PROPERTY → web.web_client_api.request.settings.ILimitedUIController.isEnabled (Runtime property descriptor)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_PROPERTY → web.web_client_api.request.settings.ILimitedUIController.isInited (Runtime property descriptor)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_PROPERTY → web.web_client_api.request.settings.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- web.web_client_api.request.settings.ILimitedUIController — DECLARES_PROPERTY → web.web_client_api.request.settings.ILimitedUIController.version (Runtime property descriptor)
- web.web_client_api.request.settings.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.request.settings.SettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.request.settings.SettingsWebApiMixin.getSettings (Runtime class dictionary)
- web.web_client_api.request.settings.SettingsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.settings.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.request.settings — IMPORTS → helpers (Runtime module namespace reference)
- web.web_client_api.request.settings — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:36Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
