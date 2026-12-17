# skeletons.ui_logging runtime API

- Module: skeletons.ui_logging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:35Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### skeletons.ui_logging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IUILoggingCore", 
    "IUILoggingListener", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.ui_logging.IUILoggingCore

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

### skeletons.ui_logging.IUILoggingCore.ensureSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.ui_logging.IUILoggingCore", 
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

### skeletons.ui_logging.IUILoggingCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.ui_logging.IUILoggingCore", 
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

### skeletons.ui_logging.IUILoggingCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.ui_logging.IUILoggingCore", 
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

### skeletons.ui_logging.IUILoggingCore.isFeatureEnabled

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.ui_logging.IUILoggingCore", 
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

### skeletons.ui_logging.IUILoggingCore.log

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.ui_logging.IUILoggingCore", 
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

### skeletons.ui_logging.IUILoggingCore.logImmediately

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.ui_logging.IUILoggingCore", 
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

### skeletons.ui_logging.IUILoggingCore.send

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.ui_logging.IUILoggingCore", 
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

### skeletons.ui_logging.IUILoggingCore.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.ui_logging.IUILoggingCore", 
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

### skeletons.ui_logging.IUILoggingListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.ui_logging.IUILoggingListener.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.ui_logging.IUILoggingListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/ui_logging.py", 
    "first_line": 44, 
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

- skeletons.ui_logging.IUILoggingCore — DECLARES_METHOD → skeletons.ui_logging.IUILoggingCore.ensureSession (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore — DECLARES_METHOD → skeletons.ui_logging.IUILoggingCore.fini (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore — DECLARES_METHOD → skeletons.ui_logging.IUILoggingCore.init (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore — DECLARES_METHOD → skeletons.ui_logging.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore — DECLARES_METHOD → skeletons.ui_logging.IUILoggingCore.log (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore — DECLARES_METHOD → skeletons.ui_logging.IUILoggingCore.logImmediately (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore — DECLARES_METHOD → skeletons.ui_logging.IUILoggingCore.send (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore — DECLARES_METHOD → skeletons.ui_logging.IUILoggingCore.start (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.ui_logging.IUILoggingListener — DECLARES_METHOD → skeletons.ui_logging.IUILoggingListener.fini (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingListener — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.ui_logging — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:35Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
