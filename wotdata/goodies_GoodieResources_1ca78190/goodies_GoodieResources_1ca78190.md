# goodies.GoodieResources runtime API

- Module: goodies.GoodieResources
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:25Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### goodies.GoodieResources

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "attribute_count": 5, 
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
  "attribute_count": 5, 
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
  "attribute_count": 5, 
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
  "attribute_count": 5, 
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
  "attribute_count": 5, 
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
  "attribute_count": 5, 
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
  "attribute_count": 11, 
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
  "owner_class": "goodies.GoodieResources.GoodieResource"
}

### goodies.GoodieResources.GoodieResource.provideCompatibleValueDescr

- Kind: method
- Signature: (cls, actualVal, isPercent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieResource"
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

### goodies.GoodieResources.GoodieValue.absolute

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue"
}

### goodies.GoodieResources.GoodieValue.delta

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue"
}

### goodies.GoodieResources.GoodieValue.increase

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue"
}

### goodies.GoodieResources.GoodieValue.percent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue"
}

### goodies.GoodieResources.GoodieValue.reduce

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.GoodieResources.GoodieValue"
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
  "attribute_count": 14, 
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
  "owner_class": "goodies.GoodieResources.TypeVar"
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

- 2026-12-12T22:41:50Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
