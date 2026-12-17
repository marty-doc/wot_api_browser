# uilogging.shop.base_loggers runtime API

- Module: uilogging.shop.base_loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:04Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### uilogging.shop.base_loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FEATURE", 
    "FlowLogger", 
    "MetricsLogger", 
    "ShopPreviewFlowLogger", 
    "ShopPreviewMetricsLogger", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### uilogging.shop.base_loggers.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.shop.base_loggers.FlowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.shop.base_loggers.FlowLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.FlowLogger", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "action", 
      "sourceItem", 
      "destinationItem", 
      "transitionMethod", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.FlowLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.FlowLogger", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "action", 
      "sourceItem", 
      "destinationItem", 
      "transitionMethod", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.FlowLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.FlowLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "sourceItem", 
      "destinationItem", 
      "transitionMethod", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.shop.base_loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.ShopPreviewFlowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.base.logger.FlowLogger"
  ]
}

### uilogging.shop.base_loggers.ShopPreviewFlowLogger.logOpenPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.ShopPreviewFlowLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.ShopPreviewMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "logBundlePurchased", 
    "logOpenPurchaseConfirmation", 
    "logPurchaseConfirmationClosed", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.shop.base_loggers.ShopPreviewMetricsLogger.logBundlePurchased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.ShopPreviewMetricsLogger.logOpenPurchaseConfirmation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.ShopPreviewMetricsLogger.logPurchaseConfirmationClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.shop.base_loggers.ShopPreviewMetricsLogger.onViewClosed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.base_loggers.ShopPreviewMetricsLogger.onViewOpen

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.shop.base_loggers.ShopPreviewMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/shop/base_loggers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.shop.base_loggers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.shop.base_loggers.FlowLogger — DECLARES_METHOD → uilogging.shop.base_loggers.FlowLogger.log (Runtime class dictionary)
- uilogging.shop.base_loggers.FlowLogger — DECLARES_METHOD → uilogging.shop.base_loggers.FlowLogger.logOnce (Runtime class dictionary)
- uilogging.shop.base_loggers.FlowLogger — DECLARES_METHOD → uilogging.shop.base_loggers.FlowLogger.stopAction (Runtime class dictionary)
- uilogging.shop.base_loggers.FlowLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.shop.base_loggers.MetricsLogger — DECLARES_METHOD → uilogging.shop.base_loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.shop.base_loggers.MetricsLogger — DECLARES_METHOD → uilogging.shop.base_loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.shop.base_loggers.MetricsLogger — DECLARES_METHOD → uilogging.shop.base_loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.shop.base_loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.shop.base_loggers.ShopPreviewFlowLogger — DECLARES_METHOD → uilogging.shop.base_loggers.ShopPreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- uilogging.shop.base_loggers.ShopPreviewFlowLogger — INHERITS → uilogging.base.logger.FlowLogger (Runtime class __bases__)
- uilogging.shop.base_loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.base_loggers.ShopPreviewMetricsLogger.logBundlePurchased (Runtime class dictionary)
- uilogging.shop.base_loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.base_loggers.ShopPreviewMetricsLogger.logOpenPurchaseConfirmation (Runtime class dictionary)
- uilogging.shop.base_loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.base_loggers.ShopPreviewMetricsLogger.logPurchaseConfirmationClosed (Runtime class dictionary)
- uilogging.shop.base_loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.base_loggers.ShopPreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.base_loggers.ShopPreviewMetricsLogger — DECLARES_METHOD → uilogging.shop.base_loggers.ShopPreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.base_loggers.ShopPreviewMetricsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.shop.base_loggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.shop.base_loggers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:04Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
