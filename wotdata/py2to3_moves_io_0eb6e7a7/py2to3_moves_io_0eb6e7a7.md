# py2to3.moves.io runtime API

- Module: py2to3.moves.io
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:33Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### py2to3.moves.io

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BytesIO", 
    "FastBytesIO", 
    "FastStringIO", 
    "PY3", 
    "StringIO", 
    "absolute_import"
  ]
}

### py2to3.moves.io.BytesIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BytesIO([buffer]) -> object

Create a buffered I/O implementation using an in-memory bytes
buffer, ready for reading and writing.

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "close", 
    "closed", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "read1", 
    "readable", 
    "readinto", 
    "readline", 
    "readlines", 
    "seek", 
    "seekable", 
    "tell", 
    "truncate", 
    "writable", 
    "write", 
    "writelines"
  ], 
  "bases": [
    "_io._BufferedIOBase"
  ]
}

### py2to3.moves.io.FastBytesIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "StringIO([s]) -- Return a StringIO-like stream for reading or writing", 
    "kind": "native_callable"
  }
}

### py2to3.moves.io.FastStringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "StringIO([s]) -- Return a StringIO-like stream for reading or writing", 
    "kind": "native_callable"
  }
}

### py2to3.moves.io.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### py2to3.moves.io.StringIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Text I/O implementation using an in-memory buffer.

The initial_value argument sets the value of object.  The newline
argument is like the one of TextIOWrapper's constructor.

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "close", 
    "closed", 
    "getvalue", 
    "line_buffering", 
    "newlines", 
    "next", 
    "read", 
    "readable", 
    "readline", 
    "seek", 
    "seekable", 
    "tell", 
    "truncate", 
    "writable", 
    "write"
  ], 
  "bases": [
    "_io._TextIOBase"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- py2to3.moves.io.BytesIO — INHERITS → _io._BufferedIOBase (Runtime class __bases__)
- py2to3.moves.io.StringIO — INHERITS → _io._TextIOBase (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:33Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
