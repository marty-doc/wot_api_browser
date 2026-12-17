# goodies.GoodieResources runtime API

- Module: goodies.GoodieResources
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:49Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### goodies.GoodieResources

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Credits", 
    "CrewExperience", 
    "Experience", 
    "FreeExperience", 
    "FrontlineExperience", 
    "Gold", 
    "GoodieResource", 
    "GoodieResourceType", 
    "GoodieValue", 
    "TYPE_CHECKING", 
    "TypeVar", 
    "absolute_import"
  ]
}

### goodies.GoodieResources.Credits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.GoodieResources.CrewExperience

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.GoodieResources.Experience

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.GoodieResources.FreeExperience

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.GoodieResources.FrontlineExperience

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.GoodieResources.Gold

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

### goodies.GoodieResources.GoodieResource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_value", 
    "iterate", 
    "provideCompatibleValueDescr", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.GoodieResources.GoodieResource.iterate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieResource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieResources.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieResources.GoodieResource.provideCompatibleValueDescr

- Kind: method
- Signature: (cls, actualVal, isPercent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieResource", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "actualVal", 
      "isPercent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieResources.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieResources.GoodieResource.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.GoodieResources.GoodieResource"
}

### goodies.GoodieResources.GoodieValue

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

### goodies.GoodieResources.GoodieValue.absolute

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue", 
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

### goodies.GoodieResources.GoodieValue.delta

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue", 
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

### goodies.GoodieResources.GoodieValue.increase

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue", 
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

### goodies.GoodieResources.GoodieValue.percent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue", 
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

### goodies.GoodieResources.GoodieValue.reduce

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue", 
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

### goodies.GoodieResources.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### goodies.GoodieResources.TypeVar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### goodies.GoodieResources.TypeVar._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.TypeVar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tvars"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 750, 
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

- goodies.GoodieResources.Credits — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.CrewExperience — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.Experience — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.FreeExperience — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.FrontlineExperience — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.Gold — INHERITS → goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.GoodieResource — DECLARES_METHOD → goodies.GoodieResources.GoodieResource.iterate (Runtime class dictionary)
- goodies.GoodieResources.GoodieResource — DECLARES_METHOD → goodies.GoodieResources.GoodieResource.provideCompatibleValueDescr (Runtime class dictionary)
- goodies.GoodieResources.GoodieResource — DECLARES_PROPERTY → goodies.GoodieResources.GoodieResource.value (Runtime property descriptor)
- goodies.GoodieResources.GoodieResource — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.GoodieResources.GoodieValue — DECLARES_METHOD → goodies.GoodieResources.GoodieValue.absolute (Runtime class dictionary)
- goodies.GoodieResources.GoodieValue — DECLARES_METHOD → goodies.GoodieResources.GoodieValue.delta (Runtime class dictionary)
- goodies.GoodieResources.GoodieValue — DECLARES_METHOD → goodies.GoodieResources.GoodieValue.increase (Runtime class dictionary)
- goodies.GoodieResources.GoodieValue — DECLARES_METHOD → goodies.GoodieResources.GoodieValue.percent (Runtime class dictionary)
- goodies.GoodieResources.GoodieValue — DECLARES_METHOD → goodies.GoodieResources.GoodieValue.reduce (Runtime class dictionary)
- goodies.GoodieResources.GoodieValue — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.GoodieResources.TypeVar — DECLARES_METHOD → goodies.GoodieResources.TypeVar._get_type_vars (Runtime class dictionary)
- goodies.GoodieResources.TypeVar — INHERITS → typing._TypingBase (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:49Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
