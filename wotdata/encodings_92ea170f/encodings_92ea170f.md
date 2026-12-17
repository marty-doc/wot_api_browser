# encodings runtime API

- Module: encodings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:26Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### encodings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CodecRegistryError", 
    "_aliases", 
    "_cache", 
    "_import_tail", 
    "_norm_encoding_map", 
    "_unknown", 
    "aliases", 
    "ascii", 
    "codecs", 
    "idna", 
    "latin_1", 
    "normalize_encoding", 
    "search_function", 
    "utf_16", 
    "utf_32", 
    "utf_8"
  ]
}

### encodings.CodecRegistryError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.LookupError", 
    "exceptions.SystemError"
  ]
}

### encodings._norm_encoding_map

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### encodings._unknown

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### encodings.normalize_encoding

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/__init__.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### encodings.search_function

- Kind: function
- Signature: (encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/encodings/__init__.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- encodings.CodecRegistryError — INHERITS → exceptions.LookupError (Runtime class __bases__)
- encodings.CodecRegistryError — INHERITS → exceptions.SystemError (Runtime class __bases__)
- encodings — IMPORTS → codecs (Runtime module namespace reference)
- encodings — IMPORTS → encodings.aliases (Runtime module namespace reference)
- encodings — IMPORTS → encodings.ascii (Runtime module namespace reference)
- encodings — IMPORTS → encodings.idna (Runtime module namespace reference)
- encodings — IMPORTS → encodings.latin_1 (Runtime module namespace reference)
- encodings — IMPORTS → encodings.utf_16 (Runtime module namespace reference)
- encodings — IMPORTS → encodings.utf_32 (Runtime module namespace reference)
- encodings — IMPORTS → encodings.utf_8 (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:26Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 10 relationships.
