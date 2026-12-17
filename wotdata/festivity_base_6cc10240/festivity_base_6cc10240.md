# festivity.base runtime API

- Module: festivity.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:42Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### festivity.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BaseFestivityProcessor", 
    "BaseFestivityRequester", 
    "BigWorld", 
    "_defaultLogger", 
    "_getProxy", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "pformat"
  ]
}

### festivity.base.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### festivity.base.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.base.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.base.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.base.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.base.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.base.AbstractSyncDataRequester", 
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
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.base.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.base.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.base.BaseFestivityProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_perform", 
    "setCommandProxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### festivity.base.BaseFestivityProcessor._perform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.base.BaseFestivityProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "command", 
      "argsList", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/festivity/base.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.base.BaseFestivityProcessor.setCommandProxy

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.base.BaseFestivityProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/festivity/base.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.base.BaseFestivityRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
  ]
}

### festivity.base.BaseFestivityRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.base.BaseFestivityRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/festivity/base.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.base.BaseFestivityRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.base.BaseFestivityRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/festivity/base.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.base._defaultLogger

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/festivity/base.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### festivity.base._getProxy

- Kind: function
- Signature: (callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/festivity/base.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.base._logger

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

### festivity.base.pformat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "object", 
      "indent", 
      "width", 
      "depth"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1", 
      "80", 
      ""
    ], 
    "filename": "scripts/common/Lib/pprint.py", 
    "first_line": 61, 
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

- festivity.base.AbstractSyncDataRequester — DECLARES_METHOD → festivity.base.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- festivity.base.AbstractSyncDataRequester — DECLARES_METHOD → festivity.base.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- festivity.base.AbstractSyncDataRequester — DECLARES_METHOD → festivity.base.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- festivity.base.AbstractSyncDataRequester — DECLARES_METHOD → festivity.base.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- festivity.base.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- festivity.base.BaseFestivityProcessor — DECLARES_METHOD → festivity.base.BaseFestivityProcessor._perform (Runtime class dictionary)
- festivity.base.BaseFestivityProcessor — DECLARES_METHOD → festivity.base.BaseFestivityProcessor.setCommandProxy (Runtime class dictionary)
- festivity.base.BaseFestivityProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- festivity.base.BaseFestivityRequester — DECLARES_METHOD → festivity.base.BaseFestivityRequester._preprocessValidData (Runtime class dictionary)
- festivity.base.BaseFestivityRequester — DECLARES_METHOD → festivity.base.BaseFestivityRequester._requestCache (Runtime class dictionary)
- festivity.base.BaseFestivityRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- festivity.base — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- festivity.base — IMPORTS → BigWorld (Runtime module namespace reference)
- festivity.base — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:42Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
