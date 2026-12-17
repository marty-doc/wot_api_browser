# web.web_client_api.uilogging runtime API

- Module: web.web_client_api.uilogging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:52Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### web.web_client_api.uilogging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Field", 
    "IUILoggingCore", 
    "LogLevels", 
    "UILoggingWebApi", 
    "W2CSchema", 
    "_UILoggingLogSchema", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.uilogging.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.uilogging.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.uilogging.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.uilogging.IUILoggingCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ensureSession", 
    "fini", 
    "init", 
    "isFeatureEnabled", 
    "log", 
    "logImmediately", 
    "send", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.uilogging.IUILoggingCore.ensureSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.uilogging.IUILoggingCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.uilogging.IUILoggingCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.uilogging.IUILoggingCore.isFeatureEnabled

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.uilogging.IUILoggingCore.log

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "feature", 
      "group", 
      "action", 
      "loglevel"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.uilogging.IUILoggingCore.logImmediately

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "feature", 
      "group", 
      "action", 
      "loglevel"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.uilogging.IUILoggingCore.send

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.uilogging.IUILoggingCore.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ensureSession"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.uilogging.LogLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEBUG", 
    "INFO", 
    "NOTSET", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.uilogging.UILoggingWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_logger", 
    "getHandlers", 
    "log", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.uilogging.UILoggingWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.UILoggingWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.uilogging.UILoggingWebApi.log

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.uilogging.UILoggingWebApi", 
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

### web.web_client_api.uilogging.W2CSchema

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

### web.web_client_api.uilogging._UILoggingLogSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "feature", 
    "group", 
    "log_action", 
    "log_level", 
    "params"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.uilogging.basestring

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

### web.web_client_api.uilogging.w2c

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

### web.web_client_api.uilogging.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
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

- web.web_client_api.uilogging.Field — DECLARES_METHOD → web.web_client_api.uilogging.Field.hasType (Runtime class dictionary)
- web.web_client_api.uilogging.Field — DECLARES_METHOD → web.web_client_api.uilogging.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.uilogging.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging.IUILoggingCore — DECLARES_METHOD → web.web_client_api.uilogging.IUILoggingCore.ensureSession (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore — DECLARES_METHOD → web.web_client_api.uilogging.IUILoggingCore.fini (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore — DECLARES_METHOD → web.web_client_api.uilogging.IUILoggingCore.init (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore — DECLARES_METHOD → web.web_client_api.uilogging.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore — DECLARES_METHOD → web.web_client_api.uilogging.IUILoggingCore.log (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore — DECLARES_METHOD → web.web_client_api.uilogging.IUILoggingCore.logImmediately (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore — DECLARES_METHOD → web.web_client_api.uilogging.IUILoggingCore.send (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore — DECLARES_METHOD → web.web_client_api.uilogging.IUILoggingCore.start (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging.LogLevels — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging.UILoggingWebApi — DECLARES_METHOD → web.web_client_api.uilogging.UILoggingWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.uilogging.UILoggingWebApi — DECLARES_METHOD → web.web_client_api.uilogging.UILoggingWebApi.log (Runtime class dictionary)
- web.web_client_api.uilogging.UILoggingWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.uilogging._UILoggingLogSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.uilogging.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:52Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 20 relationships.
