# numbers runtime API

- Module: numbers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:47Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### numbers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ABCMeta", 
    "Complex", 
    "Integral", 
    "Number", 
    "Rational", 
    "Real", 
    "abstractmethod", 
    "abstractproperty", 
    "division"
  ]
}

### numbers.ABCMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### numbers.ABCMeta._dump_registry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "numbers.ABCMeta"
}

### numbers.ABCMeta.register

- Kind: method
- Signature: (cls, subclass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "numbers.ABCMeta"
}

### numbers.Complex

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "conjugate", 
    "imag", 
    "real"
  ], 
  "bases": [
    "numbers.Number"
  ]
}

### numbers.Complex.conjugate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "numbers.Complex"
}

### numbers.Complex.imag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Complex"
}

### numbers.Complex.real

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Complex"
}

### numbers.Integral

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "denominator", 
    "numerator"
  ], 
  "bases": [
    "numbers.Rational"
  ]
}

### numbers.Integral.denominator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Integral"
}

### numbers.Integral.numerator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Integral"
}

### numbers.Number

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### numbers.Rational

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "denominator", 
    "numerator"
  ], 
  "bases": [
    "numbers.Real"
  ]
}

### numbers.Rational.denominator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Rational"
}

### numbers.Rational.numerator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Rational"
}

### numbers.Real

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "conjugate", 
    "imag", 
    "real"
  ], 
  "bases": [
    "numbers.Complex"
  ]
}

### numbers.Real.conjugate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "numbers.Real"
}

### numbers.Real.imag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Real"
}

### numbers.Real.real

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Real"
}

### numbers.abstractmethod

- Kind: function
- Signature: (funcobj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### numbers.abstractproperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- numbers.ABCMeta — DECLARES_METHOD → numbers.ABCMeta._dump_registry (Runtime class dictionary)
- numbers.ABCMeta — DECLARES_METHOD → numbers.ABCMeta.register (Runtime class dictionary)
- numbers.ABCMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- numbers.Complex — DECLARES_METHOD → numbers.Complex.conjugate (Runtime class dictionary)
- numbers.Complex — DECLARES_PROPERTY → numbers.Complex.imag (Runtime property descriptor)
- numbers.Complex — DECLARES_PROPERTY → numbers.Complex.real (Runtime property descriptor)
- numbers.Complex — INHERITS → numbers.Number (Runtime class __bases__)
- numbers.Integral — DECLARES_PROPERTY → numbers.Integral.denominator (Runtime property descriptor)
- numbers.Integral — DECLARES_PROPERTY → numbers.Integral.numerator (Runtime property descriptor)
- numbers.Integral — INHERITS → numbers.Rational (Runtime class __bases__)
- numbers.Number — INHERITS → __builtin__.object (Runtime class __bases__)
- numbers.Rational — DECLARES_PROPERTY → numbers.Rational.denominator (Runtime property descriptor)
- numbers.Rational — DECLARES_PROPERTY → numbers.Rational.numerator (Runtime property descriptor)
- numbers.Rational — INHERITS → numbers.Real (Runtime class __bases__)
- numbers.Real — DECLARES_METHOD → numbers.Real.conjugate (Runtime class dictionary)
- numbers.Real — DECLARES_PROPERTY → numbers.Real.imag (Runtime property descriptor)
- numbers.Real — DECLARES_PROPERTY → numbers.Real.real (Runtime property descriptor)
- numbers.Real — INHERITS → numbers.Complex (Runtime class __bases__)
- numbers.abstractproperty — INHERITS → __builtin__.property (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:47Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 19 relationships.
