# messenger.proto.xmpp.xmpp_string_grep runtime API

- Module: messenger.proto.xmpp.xmpp_string_grep
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:36Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.xmpp_string_grep

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "NodePrep", 
    "ResourcePrep", 
    "SoftException", 
    "XmppStringPrepError", 
    "_NODE_PREP_PROHIBITED", 
    "_StringPrepProfile", 
    "_isCharProhibited", 
    "_isCharUnassigned", 
    "absolute_import", 
    "doMappingSpaceChars", 
    "doMappingToNothing", 
    "inNodeProhibitedChars", 
    "lmap", 
    "normalizeToNFC", 
    "normalizeToNFKC", 
    "stringprep", 
    "unicode", 
    "unicodedata"
  ]
}

### messenger.proto.xmpp.xmpp_string_grep.SoftException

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

### messenger.proto.xmpp.xmpp_string_grep.XmppStringPrepError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_bidi", 
    "_checkBidi", 
    "_checkProhibited", 
    "_checkUnassigned", 
    "_doMapping", 
    "_doNormalization", 
    "_mapping", 
    "_normalization", 
    "_prohibited", 
    "_unassigned", 
    "prepare"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkBidi

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkProhibited

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkUnassigned

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._doMapping

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._doNormalization

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

### messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile.prepare

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile"
}

### messenger.proto.xmpp.xmpp_string_grep._isCharProhibited

- Kind: function
- Signature: (table, char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_grep._isCharUnassigned

- Kind: function
- Signature: (table, char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_grep.doMappingSpaceChars

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_grep.doMappingToNothing

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_grep.inNodeProhibitedChars

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_grep.lmap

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

### messenger.proto.xmpp.xmpp_string_grep.normalizeToNFC

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_grep.normalizeToNFKC

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_grep.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.xmpp_string_grep.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_grep.XmppStringPrepError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkBidi (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkProhibited (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._checkUnassigned (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._doMapping (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile._doNormalization (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile.prepare (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_grep._StringPrepProfile — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_grep.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_grep — IMPORTS → stringprep (Runtime module namespace reference)
- messenger.proto.xmpp.xmpp_string_grep — IMPORTS → unicodedata (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:36Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 12 relationships.
