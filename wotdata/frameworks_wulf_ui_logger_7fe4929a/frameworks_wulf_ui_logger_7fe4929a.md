# frameworks.wulf.ui_logger runtime API

- Module: frameworks.wulf.ui_logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:52Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### frameworks.wulf.ui_logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PyObjectEntity", 
    "UILogger", 
    "absolute_import"
  ]
}

### frameworks.wulf.ui_logger.PyObjectEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.ui_logger.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.ui_logger.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.ui_logger.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.ui_logger.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.ui_logger.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity"
}

### frameworks.wulf.ui_logger.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.ui_logger.UILogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getModel"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.ui_logger.UILogger.create

- Kind: method
- Signature: (cls, proxy, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.ui_logger.UILogger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "proxy", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/ui_logger.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.ui_logger.UILogger.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.ui_logger.UILogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/ui_logger.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.ui_logger.UILogger.getModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.ui_logger.UILogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/ui_logger.py", 
    "first_line": 15, 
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

- frameworks.wulf.ui_logger.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.ui_logger.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.ui_logger.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.ui_logger.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.ui_logger.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.ui_logger.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.ui_logger.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.ui_logger.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.ui_logger.UILogger — DECLARES_METHOD → frameworks.wulf.ui_logger.UILogger.create (Runtime class dictionary)
- frameworks.wulf.ui_logger.UILogger — DECLARES_METHOD → frameworks.wulf.ui_logger.UILogger.destroy (Runtime class dictionary)
- frameworks.wulf.ui_logger.UILogger — DECLARES_METHOD → frameworks.wulf.ui_logger.UILogger.getModel (Runtime class dictionary)
- frameworks.wulf.ui_logger.UILogger — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:52Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
