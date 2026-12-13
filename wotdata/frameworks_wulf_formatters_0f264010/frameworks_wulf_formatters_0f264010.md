# frameworks.wulf.formatters runtime API

- Module: frameworks.wulf.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:31Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### frameworks.wulf.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 5, 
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
  "attribute_count": 10, 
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
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.create

- Kind: method
- Signature: (cls, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.getDateFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.getNumberFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.getRealFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.getTimeFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.NumberFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 12, 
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
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

### frameworks.wulf.formatters.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

### frameworks.wulf.formatters.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

### frameworks.wulf.formatters.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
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
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

### frameworks.wulf.formatters.RealFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 4, 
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

- 2026-12-12T22:40:31Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
