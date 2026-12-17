# cStringIO runtime API

- Module: cStringIO
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:19Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### cStringIO

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

A simple fast partial StringIO replacement.

This module provides a simple useful replacement for
the StringIO module that is written in C.  It does not provide the
full generality of StringIO, but it provides enough for most
applications and is especially useful in conjunction with the
pickle module.

Usage:

  from cStringIO import StringIO

  an_output_stream=StringIO()
  an_output_stream.write(some_stuff)
  ...
  value=an_output_stream.getvalue()

  an_input_stream=StringIO(a_string)
  spam=an_input_stream.readline()
  spam=an_input_stream.read(5)
  an_input_stream.seek(0)           # OK, start over
  spam=an_input_stream.read()       # and read it all
  
If someone else wants to provide a more complete implementation,
go for it. :-)  

cStringIO.c,v 1.29 1999/06/15 14:10:27 jim Exp


Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "InputType", 
    "OutputType", 
    "StringIO", 
    "cStringIO_CAPI"
  ]
}

### cStringIO.InputType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Simple type for treating strings as input file streams

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "close", 
    "closed", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "reset", 
    "seek", 
    "tell", 
    "truncate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cStringIO.OutputType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Simple type for output to strings.

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "close", 
    "closed", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "reset", 
    "seek", 
    "softspace", 
    "tell", 
    "truncate", 
    "write", 
    "writelines"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cStringIO.StringIO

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cStringIO.InputType — INHERITS → __builtin__.object (Runtime class __bases__)
- cStringIO.OutputType — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:19Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
