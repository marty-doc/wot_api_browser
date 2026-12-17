# goodies.goodie_multiple_resources runtime API

- Module: goodies.goodie_multiple_resources
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:48Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### goodies.goodie_multiple_resources

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FreeXpCrewXpMultiResourceList", 
    "FreeXpMainXpMultiResourceList", 
    "GoodieMultiResourceList", 
    "GoodieMultiValueDescr", 
    "GoodieValue", 
    "MultiValueResourceObject", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "res"
  ]
}

### goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSupportedResourceSubTypes"
  ], 
  "bases": [
    "goodies.goodie_multiple_resources.GoodieMultiResourceList"
  ]
}

### goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList._getSupportedResourceSubTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSupportedResourceSubTypes"
  ], 
  "bases": [
    "goodies.goodie_multiple_resources.GoodieMultiResourceList"
  ]
}

### goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList._getSupportedResourceSubTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieMultiResourceList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSupportedResourceSubTypes", 
    "_subResources", 
    "iterate", 
    "provideCompatibleValueDescr"
  ], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.goodie_multiple_resources.GoodieMultiResourceList._getSupportedResourceSubTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiResourceList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieMultiResourceList.iterate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiResourceList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieMultiResourceList.provideCompatibleValueDescr

- Kind: method
- Signature: (cls, actualVal, isPercent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiResourceList", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "actualVal", 
      "isPercent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieMultiValueDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "delta", 
    "increase", 
    "reduce"
  ], 
  "bases": [
    "goodies.GoodieValue.GoodieValue"
  ]
}

### goodies.goodie_multiple_resources.GoodieMultiValueDescr.delta

- Kind: method
- Signature: (self, xList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiValueDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieMultiValueDescr.increase

- Kind: method
- Signature: (self, xList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiValueDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieMultiValueDescr.reduce

- Kind: method
- Signature: (self, xList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiValueDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/goodies/goodie_multiple_resources.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "absolute", 
    "delta", 
    "increase", 
    "isAbsolute", 
    "percent", 
    "reduce", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.goodie_multiple_resources.GoodieValue.absolute

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieValue.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieValue.delta

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "x"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieValue.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieValue.increase

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "x"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieValue.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieValue.percent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieValue.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.GoodieValue.reduce

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "x"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieValue.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.goodie_multiple_resources.MultiValueResourceObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_MultiValueResourceObject__values", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.goodie_multiple_resources.MultiValueResourceObject.values

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_multiple_resources.MultiValueResourceObject"
}

### goodies.goodie_multiple_resources.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList — DECLARES_METHOD → goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList — INHERITS → goodies.goodie_multiple_resources.GoodieMultiResourceList (Runtime class __bases__)
- goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList — DECLARES_METHOD → goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList — INHERITS → goodies.goodie_multiple_resources.GoodieMultiResourceList (Runtime class __bases__)
- goodies.goodie_multiple_resources.GoodieMultiResourceList — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiResourceList — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieMultiResourceList.iterate (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiResourceList — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieMultiResourceList.provideCompatibleValueDescr (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiResourceList — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_multiple_resources.GoodieMultiValueDescr — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieMultiValueDescr.delta (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiValueDescr — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieMultiValueDescr.increase (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiValueDescr — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieMultiValueDescr.reduce (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiValueDescr — INHERITS → goodies.GoodieValue.GoodieValue (Runtime class __bases__)
- goodies.goodie_multiple_resources.GoodieValue — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieValue.absolute (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieValue — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieValue.delta (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieValue — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieValue.increase (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieValue — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieValue.percent (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieValue — DECLARES_METHOD → goodies.goodie_multiple_resources.GoodieValue.reduce (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieValue — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.goodie_multiple_resources.MultiValueResourceObject — DECLARES_PROPERTY → goodies.goodie_multiple_resources.MultiValueResourceObject.values (Runtime property descriptor)
- goodies.goodie_multiple_resources.MultiValueResourceObject — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.goodie_multiple_resources — IMPORTS → goodies.GoodieResources (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:48Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
