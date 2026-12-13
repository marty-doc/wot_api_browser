# intervals runtime API

- Module: intervals
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:38Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### intervals

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Interval", 
    "_Interval", 
    "absolute_import", 
    "collections"
  ]
}

### intervals.Interval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "EMPTY", 
    "_Interval__compare"
  ], 
  "bases": [
    "intervals.Interval"
  ]
}

### intervals.Interval._Interval__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "intervals.Interval"
}

### intervals._Interval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Interval(begin, end)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "begin", 
    "end"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### intervals._Interval._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "intervals._Interval"
}

### intervals._Interval._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Interval object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "intervals._Interval"
}

### intervals._Interval._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Interval object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "intervals._Interval"
}

### intervals._Interval.begin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "intervals._Interval"
}

### intervals._Interval.end

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "intervals._Interval"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- intervals.Interval — DECLARES_METHOD → intervals.Interval._Interval__compare (Runtime class dictionary)
- intervals.Interval — INHERITS → intervals.Interval (Runtime class __bases__)
- intervals._Interval — DECLARES_METHOD → intervals._Interval._asdict (Runtime class dictionary)
- intervals._Interval — DECLARES_METHOD → intervals._Interval._make (Runtime class dictionary)
- intervals._Interval — DECLARES_METHOD → intervals._Interval._replace (Runtime class dictionary)
- intervals._Interval — DECLARES_PROPERTY → intervals._Interval.begin (Runtime property descriptor)
- intervals._Interval — DECLARES_PROPERTY → intervals._Interval.end (Runtime property descriptor)
- intervals._Interval — INHERITS → __builtin__.tuple (Runtime class __bases__)
- intervals — IMPORTS → collections (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:38Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
