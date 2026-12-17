# typing.io runtime API

- Module: typing.io
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:52Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### typing.io

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BinaryIO", 
    "IO", 
    "TextIO"
  ]
}

### typing.io.BinaryIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "write"
  ], 
  "bases": [
    "typing.IO"
  ]
}

### typing.io.BinaryIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.BinaryIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "close", 
    "closed", 
    "fileno", 
    "flush", 
    "isatty", 
    "mode", 
    "name", 
    "read", 
    "readable", 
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
    "typing.Generic"
  ]
}

### typing.io.IO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.closed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.io.IO"
}

### typing.io.IO.fileno

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.io.IO"
}

### typing.io.IO.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.io.IO"
}

### typing.io.IO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.readable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "limit"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offset", 
      "whence"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.seekable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 147523, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.writable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.IO.writelines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.io.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lines"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io.TextIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "buffer", 
    "encoding", 
    "errors", 
    "line_buffering", 
    "newlines"
  ], 
  "bases": [
    "typing.IO"
  ]
}

### typing.io.TextIO.buffer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.io.TextIO"
}

### typing.io.TextIO.encoding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.io.TextIO"
}

### typing.io.TextIO.errors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.io.TextIO"
}

### typing.io.TextIO.line_buffering

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.io.TextIO"
}

### typing.io.TextIO.newlines

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.io.TextIO"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- typing.io.BinaryIO — DECLARES_METHOD → typing.io.BinaryIO.write (Runtime class dictionary)
- typing.io.BinaryIO — INHERITS → typing.IO (Runtime class __bases__)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.close (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.fileno (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.flush (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.isatty (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.read (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.readable (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.readline (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.readlines (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.seek (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.seekable (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.tell (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.truncate (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.writable (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.write (Runtime class dictionary)
- typing.io.IO — DECLARES_METHOD → typing.io.IO.writelines (Runtime class dictionary)
- typing.io.IO — DECLARES_PROPERTY → typing.io.IO.closed (Runtime property descriptor)
- typing.io.IO — DECLARES_PROPERTY → typing.io.IO.mode (Runtime property descriptor)
- typing.io.IO — DECLARES_PROPERTY → typing.io.IO.name (Runtime property descriptor)
- typing.io.IO — INHERITS → typing.Generic (Runtime class __bases__)
- typing.io.TextIO — DECLARES_PROPERTY → typing.io.TextIO.buffer (Runtime property descriptor)
- typing.io.TextIO — DECLARES_PROPERTY → typing.io.TextIO.encoding (Runtime property descriptor)
- typing.io.TextIO — DECLARES_PROPERTY → typing.io.TextIO.errors (Runtime property descriptor)
- typing.io.TextIO — DECLARES_PROPERTY → typing.io.TextIO.line_buffering (Runtime property descriptor)
- typing.io.TextIO — DECLARES_PROPERTY → typing.io.TextIO.newlines (Runtime property descriptor)
- typing.io.TextIO — INHERITS → typing.IO (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:52Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 27 relationships.
