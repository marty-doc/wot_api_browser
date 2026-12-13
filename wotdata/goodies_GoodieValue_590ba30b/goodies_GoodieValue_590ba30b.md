# goodies.GoodieValue runtime API

- Module: goodies.GoodieValue
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:26Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### goodies.GoodieValue

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GoodieValue", 
    "GoodieValueType", 
    "SoftException", 
    "TypeVar", 
    "absolute_import", 
    "division", 
    "floor", 
    "round_py2_style_int"
  ]
}

### goodies.GoodieValue.GoodieValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### goodies.GoodieValue.GoodieValue.absolute

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

### goodies.GoodieValue.GoodieValue.delta

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

### goodies.GoodieValue.GoodieValue.increase

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

### goodies.GoodieValue.GoodieValue.percent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

### goodies.GoodieValue.GoodieValue.reduce

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

### goodies.GoodieValue.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### goodies.GoodieValue.TypeVar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### goodies.GoodieValue.TypeVar._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieValue.TypeVar"
}

### goodies.GoodieValue.floor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

floor(x)

Return the floor of x as a float.
This is the largest integral value <= x.

Attributes JSON:
{
  "callable": true
}

### goodies.GoodieValue.round_py2_style_int

- Kind: function
- Signature: (number)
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

- goodies.GoodieValue.GoodieValue — DECLARES_METHOD → goodies.GoodieValue.GoodieValue.absolute (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue — DECLARES_METHOD → goodies.GoodieValue.GoodieValue.delta (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue — DECLARES_METHOD → goodies.GoodieValue.GoodieValue.increase (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue — DECLARES_METHOD → goodies.GoodieValue.GoodieValue.percent (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue — DECLARES_METHOD → goodies.GoodieValue.GoodieValue.reduce (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.GoodieValue.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- goodies.GoodieValue.TypeVar — DECLARES_METHOD → goodies.GoodieValue.TypeVar._get_type_vars (Runtime class dictionary)
- goodies.GoodieValue.TypeVar — INHERITS → typing._TypingBase (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:50Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
