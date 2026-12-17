# unicodedata runtime API

- Module: unicodedata
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:06Z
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
  "attribute_count": 16, 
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
  "attribute_count": 13, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bidirectional(unichr)\n\nReturns the bidirectional class assigned to the Unicode character\nunichr as string. If no such value is defined, an empty string is\nreturned.", 
    "kind": "native_callable"
  }
}

### unicodedata.category

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

category(unichr)

Returns the general category assigned to the Unicode character
unichr as string.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "category(unichr)\n\nReturns the general category assigned to the Unicode character\nunichr as string.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "combining(unichr)\n\nReturns the canonical combining class assigned to the Unicode\ncharacter unichr as integer. Returns 0 if no combining class is\ndefined.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "decimal(unichr[, default])\n\nReturns the decimal value assigned to the Unicode character unichr\nas integer. If no such value is defined, default is returned, or, if\nnot given, ValueError is raised.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "decomposition(unichr)\n\nReturns the character decomposition mapping assigned to the Unicode\ncharacter unichr as string. An empty string is returned in case no\nsuch mapping is defined.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "digit(unichr[, default])\n\nReturns the digit value assigned to the Unicode character unichr as\ninteger. If no such value is defined, default is returned, or, if\nnot given, ValueError is raised.", 
    "kind": "native_callable"
  }
}

### unicodedata.east_asian_width

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

east_asian_width(unichr)

Returns the east asian width assigned to the Unicode character
unichr as string.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "east_asian_width(unichr)\n\nReturns the east asian width assigned to the Unicode character\nunichr as string.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "lookup(name)\n\nLook up character by name.  If a character with the\ngiven name is found, return the corresponding Unicode\ncharacter.  If not found, KeyError is raised.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "mirrored(unichr)\n\nReturns the mirrored property assigned to the Unicode character\nunichr as integer. Returns 1 if the character has been identified as\na \"mirrored\" character in bidirectional text, 0 otherwise.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "name(unichr[, default])\nReturns the name assigned to the Unicode character unichr as a\nstring. If no name is defined, default is returned, or, if not\ngiven, ValueError is raised.", 
    "kind": "native_callable"
  }
}

### unicodedata.normalize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

normalize(form, unistr)

Return the normal form 'form' for the Unicode string unistr.  Valid
values for form are 'NFC', 'NFKC', 'NFD', and 'NFKD'.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "normalize(form, unistr)\n\nReturn the normal form 'form' for the Unicode string unistr.  Valid\nvalues for form are 'NFC', 'NFKC', 'NFD', and 'NFKD'.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "numeric(unichr[, default])\n\nReturns the numeric value assigned to the Unicode character unichr\nas float. If no such value is defined, default is returned, or, if\nnot given, ValueError is raised.", 
    "kind": "native_callable"
  }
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

- 2026-12-17T13:14:06Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 1 relationships.
