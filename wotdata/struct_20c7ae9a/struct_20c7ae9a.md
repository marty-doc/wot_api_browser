# _struct runtime API

- Module: _struct
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:54Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### _struct

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Functions to convert between Python values and C structs represented
as Python strings. It uses format strings (explained below) as compact
descriptions of the lay-out of the C structs and the intended conversion
to/from Python values.

The optional first format char indicates byte order, size and alignment:
  @: native order, size & alignment (default)
  =: native order, std. size & alignment
  <: little-endian, std. size & alignment
  >: big-endian, std. size & alignment
  !: same as >

The remaining chars indicate types of args and must match exactly;
these can be preceded by a decimal repeat count:
  x: pad byte (no data); c:char; b:signed byte; B:unsigned byte;
  ?: _Bool (requires C99; if not available, char is used instead)
  h:short; H:unsigned short; i:int; I:unsigned int;
  l:long; L:unsigned long; f:float; d:double.
Special cases (preceding decimal count indicates length):
  s:string (array of char); p: pascal string (with count byte).
Special case (only available in native format):
  P:an integer type that is wide enough to hold a pointer.
Special case (not in native mode unless 'long long' in platform C):
  q:long long; Q:unsigned long long
Whitespace between formats is ignored.

The variable struct.error is an exception raised on errors.


Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Struct", 
    "_PY_STRUCT_FLOAT_COERCE", 
    "_PY_STRUCT_RANGE_CHECKING", 
    "_clearcache", 
    "calcsize", 
    "error", 
    "pack", 
    "pack_into", 
    "unpack", 
    "unpack_from"
  ]
}

### _struct.Struct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Compiled struct object

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "format", 
    "pack", 
    "pack_into", 
    "size", 
    "unpack", 
    "unpack_from"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _struct._PY_STRUCT_FLOAT_COERCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _struct._PY_STRUCT_RANGE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _struct._clearcache

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Clear the internal cache.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Clear the internal cache.", 
    "kind": "native_callable"
  }
}

### _struct.calcsize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Return size of C struct described by format string fmt.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Return size of C struct described by format string fmt.", 
    "kind": "native_callable"
  }
}

### _struct.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### _struct.pack

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Return string containing values v1, v2, ... packed according to fmt.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Return string containing values v1, v2, ... packed according to fmt.", 
    "kind": "native_callable"
  }
}

### _struct.pack_into

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Pack the values v1, v2, ... according to fmt.
Write the packed bytes into the writable buffer buf starting at offset.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Pack the values v1, v2, ... according to fmt.\nWrite the packed bytes into the writable buffer buf starting at offset.", 
    "kind": "native_callable"
  }
}

### _struct.unpack

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Unpack the string containing packed C structure data, according to fmt.
Requires len(string) == calcsize(fmt).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Unpack the string containing packed C structure data, according to fmt.\nRequires len(string) == calcsize(fmt).", 
    "kind": "native_callable"
  }
}

### _struct.unpack_from

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Unpack the buffer, containing packed C structure data, according to
fmt, starting at offset. Requires len(buffer[offset:]) >= calcsize(fmt).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Unpack the buffer, containing packed C structure data, according to\nfmt, starting at offset. Requires len(buffer[offset:]) >= calcsize(fmt).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _struct.Struct — INHERITS → __builtin__.object (Runtime class __bases__)
- _struct.error — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:54Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 2 relationships.
