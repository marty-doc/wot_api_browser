# goodies.GoodieConditions runtime API

- Module: goodies.GoodieConditions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:49Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### goodies.GoodieConditions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Condition", 
    "GoodieConditionType", 
    "MaxVehicleLevel", 
    "TypeVar", 
    "absolute_import"
  ]
}

### goodies.GoodieConditions.Condition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.GoodieConditions.Condition.check

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieConditions.Condition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieConditions.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.GoodieConditions.MaxVehicleLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieConditions.Condition"
  ]
}

### goodies.GoodieConditions.TypeVar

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

### goodies.GoodieConditions.TypeVar._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieConditions.TypeVar", 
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

- goodies.GoodieConditions.Condition — DECLARES_METHOD → goodies.GoodieConditions.Condition.check (Runtime class dictionary)
- goodies.GoodieConditions.Condition — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.GoodieConditions.MaxVehicleLevel — INHERITS → goodies.GoodieConditions.Condition (Runtime class __bases__)
- goodies.GoodieConditions.TypeVar — DECLARES_METHOD → goodies.GoodieConditions.TypeVar._get_type_vars (Runtime class dictionary)
- goodies.GoodieConditions.TypeVar — INHERITS → typing._TypingBase (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:49Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
