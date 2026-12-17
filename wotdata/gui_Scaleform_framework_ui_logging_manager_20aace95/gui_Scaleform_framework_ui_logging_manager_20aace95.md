# gui.Scaleform.framework.ui_logging_manager runtime API

- Module: gui.Scaleform.framework.ui_logging_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:39Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.ui_logging_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IUILoggingCore", 
    "UILoggerManager", 
    "UILoggerManagerMeta", 
    "absolute_import", 
    "dependency", 
    "flashObject2Dict", 
    "noexcept"
  ]
}

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore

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

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.ensureSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore", 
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

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore", 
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

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore", 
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

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.isFeatureEnabled

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore", 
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

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.log

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore", 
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

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.logImmediately

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore", 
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

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.send

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore", 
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

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore", 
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

### gui.Scaleform.framework.ui_logging_manager.UILoggerManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_logger", 
    "onLog"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta"
  ]
}

### gui.Scaleform.framework.ui_logging_manager.UILoggerManager.onLog

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.UILoggerManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onLog"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta.onLog

- Kind: method
- Signature: (self, feature, group, action, logLevel, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "feature", 
      "group", 
      "action", 
      "logLevel", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UILoggerManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ui_logging_manager.flashObject2Dict

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.ui_logging_manager.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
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

- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.ensureSession (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.fini (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.init (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.log (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.logImmediately (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.send (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.start (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta.onLog (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.ui_logging_manager.UILoggerManager — DECLARES_METHOD → gui.Scaleform.framework.ui_logging_manager.UILoggerManager.onLog (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.UILoggerManager — INHERITS → gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.ui_logging_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:39Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
