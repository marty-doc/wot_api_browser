# frameworks.wulf.formatters runtime API

- Module: frameworks.wulf.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:50Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### frameworks.wulf.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DateFormatType", 
    "Formatters", 
    "NumberFormatType", 
    "PyObjectEntity", 
    "RealFormatType", 
    "TimeFormatType", 
    "absolute_import", 
    "typing"
  ]
}

### frameworks.wulf.formatters.DateFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LONG_FORMAT", 
    "SHORT_FORMAT", 
    "YEAR_MONTH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.formatters.Formatters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "caseMap", 
    "create", 
    "destroy", 
    "getDateFormat", 
    "getNumberFormat", 
    "getRealFormat", 
    "getTimeFormat"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.formatters.Formatters.caseMap

- Kind: method
- Signature: (self, value, caseType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "caseType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.formatters.Formatters.create

- Kind: method
- Signature: (cls, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.formatters.Formatters.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.formatters.Formatters.getDateFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.formatters.Formatters.getNumberFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.formatters.Formatters.getRealFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "value", 
      "formatType", 
      "fractionLen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.formatters.Formatters.getTimeFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "formatType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/formatters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.formatters.NumberFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GOLD", 
    "INTEGRAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.formatters.PyObjectEntity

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

### frameworks.wulf.formatters.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity", 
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

### frameworks.wulf.formatters.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity", 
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

### frameworks.wulf.formatters.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity", 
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

### frameworks.wulf.formatters.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity", 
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

### frameworks.wulf.formatters.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

### frameworks.wulf.formatters.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity", 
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

### frameworks.wulf.formatters.RealFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FRACTIONAL", 
    "WO_ZERO_DIGITS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.formatters.TimeFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LONG_FORMAT", 
    "SHORT_FORMAT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks.wulf.formatters.DateFormatType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.formatters.Formatters — DECLARES_METHOD → frameworks.wulf.formatters.Formatters.caseMap (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters — DECLARES_METHOD → frameworks.wulf.formatters.Formatters.create (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters — DECLARES_METHOD → frameworks.wulf.formatters.Formatters.destroy (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters — DECLARES_METHOD → frameworks.wulf.formatters.Formatters.getDateFormat (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters — DECLARES_METHOD → frameworks.wulf.formatters.Formatters.getNumberFormat (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters — DECLARES_METHOD → frameworks.wulf.formatters.Formatters.getRealFormat (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters — DECLARES_METHOD → frameworks.wulf.formatters.Formatters.getTimeFormat (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.formatters.NumberFormatType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.formatters.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.formatters.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.formatters.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.formatters.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.formatters.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.formatters.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.formatters.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.formatters.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.formatters.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.formatters.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.formatters.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.formatters.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.formatters.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.formatters.RealFormatType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.formatters.TimeFormatType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.formatters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:50Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
