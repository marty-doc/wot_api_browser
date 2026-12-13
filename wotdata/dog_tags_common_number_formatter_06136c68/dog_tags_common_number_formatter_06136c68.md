# dog_tags_common.number_formatter runtime API

- Module: dog_tags_common.number_formatter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:00Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### dog_tags_common.number_formatter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ComponentNumberType", 
    "_TRAILING_ZEROES_RE", 
    "_formatMillions", 
    "_formatThousands", 
    "_millionDivider", 
    "_replacements", 
    "absolute_import", 
    "customRound", 
    "defaultdict", 
    "division", 
    "floor", 
    "formatComponentValue", 
    "formatNumber", 
    "formatPercentage", 
    "language", 
    "re", 
    "typing"
  ]
}

### dog_tags_common.number_formatter.ComponentNumberType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "NUMBER", 
    "PERCENTAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### dog_tags_common.number_formatter._formatMillions

- Kind: function
- Signature: (locale, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.number_formatter._formatThousands

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.number_formatter.customRound

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.number_formatter.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### dog_tags_common.number_formatter.floor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

floor(x)

Return the floor of x as a float.
This is the largest integral value <= x.

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.number_formatter.formatComponentValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.number_formatter.formatNumber

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.number_formatter.formatPercentage

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dog_tags_common.number_formatter.language

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dog_tags_common.number_formatter.ComponentNumberType — INHERITS → enum.Enum (Runtime class __bases__)
- dog_tags_common.number_formatter.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- dog_tags_common.number_formatter — IMPORTS → re (Runtime module namespace reference)
- dog_tags_common.number_formatter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:13Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 4 relationships.
