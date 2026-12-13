# gui.shared.formatters.ranges runtime API

- Module: gui.shared.formatters.ranges
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:02Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.shared.formatters.ranges

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "absolute_import", 
    "int2roman", 
    "lmap", 
    "numberRanges", 
    "range", 
    "romanStringRanges", 
    "stringRanges", 
    "toRangeString", 
    "toRomanRangeString"
  ]
}

### gui.shared.formatters.ranges.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.ranges.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.ranges.numberRanges

- Kind: function
- Signature: (sequence, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.ranges.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.shared.formatters.ranges.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ranges.range"
}

### gui.shared.formatters.ranges.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ranges.range"
}

### gui.shared.formatters.ranges.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.formatters.ranges.range"
}

### gui.shared.formatters.ranges.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ranges.range"
}

### gui.shared.formatters.ranges.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ranges.range"
}

### gui.shared.formatters.ranges.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ranges.range"
}

### gui.shared.formatters.ranges.romanStringRanges

- Kind: function
- Signature: (sequence, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.ranges.stringRanges

- Kind: function
- Signature: (sequence, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.ranges.toRangeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.formatters.ranges.toRomanRangeString

- Kind: function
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

- gui.shared.formatters.ranges.range — DECLARES_METHOD → gui.shared.formatters.ranges.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.formatters.ranges.range — DECLARES_METHOD → gui.shared.formatters.ranges.range.count (Runtime class dictionary)
- gui.shared.formatters.ranges.range — DECLARES_METHOD → gui.shared.formatters.ranges.range.index (Runtime class dictionary)
- gui.shared.formatters.ranges.range — DECLARES_PROPERTY → gui.shared.formatters.ranges.range.start (Runtime property descriptor)
- gui.shared.formatters.ranges.range — DECLARES_PROPERTY → gui.shared.formatters.ranges.range.step (Runtime property descriptor)
- gui.shared.formatters.ranges.range — DECLARES_PROPERTY → gui.shared.formatters.ranges.range.stop (Runtime property descriptor)
- gui.shared.formatters.ranges.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:02Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 7 relationships.
