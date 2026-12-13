# unicodedata runtime API

- Module: unicodedata
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:17Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### unicodedata

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

This module provides access to the Unicode Character Database which
defines character properties for all Unicode characters. The data in
this database is based on the UnicodeData.txt file version
5.2.0 which is publically available from ftp://ftp.unicode.org/.

The module uses the same names and symbols as defined by the
UnicodeData File Format 5.2.0 (see
http://www.unicode.org/reports/tr44/tr44-4.html).

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "UCD", 
    "bidirectional", 
    "category", 
    "combining", 
    "decimal", 
    "decomposition", 
    "digit", 
    "east_asian_width", 
    "lookup", 
    "mirrored", 
    "name", 
    "normalize", 
    "numeric", 
    "ucd_3_2_0", 
    "ucnhash_CAPI", 
    "unidata_version"
  ]
}

### unicodedata.UCD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "bidirectional", 
    "category", 
    "combining", 
    "decimal", 
    "decomposition", 
    "digit", 
    "east_asian_width", 
    "lookup", 
    "mirrored", 
    "name", 
    "normalize", 
    "numeric", 
    "unidata_version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### unicodedata.bidirectional

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bidirectional(unichr)

Returns the bidirectional class assigned to the Unicode character
unichr as string. If no such value is defined, an empty string is
returned.

Attributes JSON:
{
  "callable": true
}

### unicodedata.category

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

category(unichr)

Returns the general category assigned to the Unicode character
unichr as string.

Attributes JSON:
{
  "callable": true
}

### unicodedata.combining

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

combining(unichr)

Returns the canonical combining class assigned to the Unicode
character unichr as integer. Returns 0 if no combining class is
defined.

Attributes JSON:
{
  "callable": true
}

### unicodedata.decimal

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

decimal(unichr[, default])

Returns the decimal value assigned to the Unicode character unichr
as integer. If no such value is defined, default is returned, or, if
not given, ValueError is raised.

Attributes JSON:
{
  "callable": true
}

### unicodedata.decomposition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

decomposition(unichr)

Returns the character decomposition mapping assigned to the Unicode
character unichr as string. An empty string is returned in case no
such mapping is defined.

Attributes JSON:
{
  "callable": true
}

### unicodedata.digit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

digit(unichr[, default])

Returns the digit value assigned to the Unicode character unichr as
integer. If no such value is defined, default is returned, or, if
not given, ValueError is raised.

Attributes JSON:
{
  "callable": true
}

### unicodedata.east_asian_width

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

east_asian_width(unichr)

Returns the east asian width assigned to the Unicode character
unichr as string.

Attributes JSON:
{
  "callable": true
}

### unicodedata.lookup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lookup(name)

Look up character by name.  If a character with the
given name is found, return the corresponding Unicode
character.  If not found, KeyError is raised.

Attributes JSON:
{
  "callable": true
}

### unicodedata.mirrored

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

mirrored(unichr)

Returns the mirrored property assigned to the Unicode character
unichr as integer. Returns 1 if the character has been identified as
a "mirrored" character in bidirectional text, 0 otherwise.

Attributes JSON:
{
  "callable": true
}

### unicodedata.name

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

name(unichr[, default])
Returns the name assigned to the Unicode character unichr as a
string. If no name is defined, default is returned, or, if not
given, ValueError is raised.

Attributes JSON:
{
  "callable": true
}

### unicodedata.normalize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

normalize(form, unistr)

Return the normal form 'form' for the Unicode string unistr.  Valid
values for form are 'NFC', 'NFKC', 'NFD', and 'NFKD'.

Attributes JSON:
{
  "callable": true
}

### unicodedata.numeric

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

numeric(unichr[, default])

Returns the numeric value assigned to the Unicode character unichr
as float. If no such value is defined, default is returned, or, if
not given, ValueError is raised.

Attributes JSON:
{
  "callable": true
}

### unicodedata.unidata_version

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

- unicodedata.UCD — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:17Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 1 relationships.
