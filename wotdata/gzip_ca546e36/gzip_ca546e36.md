# gzip runtime API

- Module: gzip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:59Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gzip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "FCOMMENT", 
    "FEXTRA", 
    "FHCRC", 
    "FNAME", 
    "FTEXT", 
    "GzipFile", 
    "READ", 
    "WRITE", 
    "_test", 
    "io", 
    "open", 
    "os", 
    "read32", 
    "struct", 
    "sys", 
    "time", 
    "write32u", 
    "zlib"
  ]
}

### gzip.FCOMMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gzip.FEXTRA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gzip.FHCRC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gzip.FNAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gzip.FTEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gzip.GzipFile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_add_read_data", 
    "_check_closed", 
    "_init_read", 
    "_init_write", 
    "_read", 
    "_read_eof", 
    "_read_gzip_header", 
    "_unread", 
    "_write_gzip_header", 
    "close", 
    "closed", 
    "filename", 
    "fileno", 
    "flush", 
    "max_read_chunk", 
    "myfileobj", 
    "read", 
    "readable", 
    "readline", 
    "rewind", 
    "seek", 
    "seekable", 
    "writable", 
    "write"
  ], 
  "bases": [
    "io.BufferedIOBase"
  ]
}

### gzip.GzipFile._add_read_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile._check_closed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile._init_read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile._init_write

- Kind: method
- Signature: (self, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filename"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile._read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1024"
    ], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile._read_eof

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile._read_gzip_header

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile._unread

- Kind: method
- Signature: (self, buf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buf"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile._write_gzip_header

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.closed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.filename

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.fileno

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.flush

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zlib_mode"
    ], 
    "code_flags": 67, 
    "defaults": [
      "2"
    ], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.readable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.rewind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offset", 
      "whence"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.seekable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.writable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.GzipFile.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gzip.GzipFile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.READ

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gzip.WRITE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gzip._test

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "filename", 
      "mode", 
      "compresslevel"
    ], 
    "code_flags": 67, 
    "defaults": [
      "rb", 
      "9"
    ], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.read32

- Kind: function
- Signature: (input)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "input"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gzip.write32u

- Kind: function
- Signature: (output, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "output", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/gzip.py", 
    "first_line": 19, 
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

- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile._add_read_data (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile._check_closed (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile._init_read (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile._init_write (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile._read (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile._read_eof (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile._read_gzip_header (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile._unread (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile._write_gzip_header (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.close (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.fileno (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.flush (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.read (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.readable (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.readline (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.rewind (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.seek (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.seekable (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.writable (Runtime class dictionary)
- gzip.GzipFile — DECLARES_METHOD → gzip.GzipFile.write (Runtime class dictionary)
- gzip.GzipFile — DECLARES_PROPERTY → gzip.GzipFile.closed (Runtime property descriptor)
- gzip.GzipFile — DECLARES_PROPERTY → gzip.GzipFile.filename (Runtime property descriptor)
- gzip.GzipFile — INHERITS → io.BufferedIOBase (Runtime class __bases__)
- gzip — IMPORTS → io (Runtime module namespace reference)
- gzip — IMPORTS → os (Runtime module namespace reference)
- gzip — IMPORTS → struct (Runtime module namespace reference)
- gzip — IMPORTS → sys (Runtime module namespace reference)
- gzip — IMPORTS → time (Runtime module namespace reference)
- gzip — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:59Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 29 relationships.
