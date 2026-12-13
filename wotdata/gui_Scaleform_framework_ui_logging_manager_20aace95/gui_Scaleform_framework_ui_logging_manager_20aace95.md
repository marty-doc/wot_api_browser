# gui.Scaleform.framework.ui_logging_manager runtime API

- Module: gui.Scaleform.framework.ui_logging_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:22Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.ui_logging_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 12, 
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
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.isFeatureEnabled

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.log

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.logImmediately

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.send

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

### gui.Scaleform.framework.ui_logging_manager.UILoggerManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.UILoggerManager"
}

### gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta"
}

### gui.Scaleform.framework.ui_logging_manager.flashObject2Dict

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.framework.ui_logging_manager.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:29:22Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
