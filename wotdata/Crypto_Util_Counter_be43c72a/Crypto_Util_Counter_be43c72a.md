# Crypto.Util.Counter runtime API

- Module: Crypto.Util.Counter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:52Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### Crypto.Util.Counter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BytesIO", 
    "DisableShortcut_DeprecationWarning", 
    "_counter", 
    "_deprecated", 
    "_encode", 
    "b", 
    "bchr", 
    "bord", 
    "bstr", 
    "new", 
    "struct", 
    "sys", 
    "tobytes", 
    "tostr", 
    "warnings"
  ]
}

### Crypto.Util.Counter.BytesIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "close", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "seek", 
    "tell", 
    "truncate", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### Crypto.Util.Counter.BytesIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "length"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizehint"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.BytesIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.Counter.BytesIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.DisableShortcut_DeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoDeprecationWarning"
  ]
}

### Crypto.Util.Counter._deprecated

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### Crypto.Util.Counter._encode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "n", 
      "nbytes", 
      "little_endian"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/Lib/Crypto/Util/Counter.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.b

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.bchr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.bord

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.bstr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.new

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "nbits", 
      "prefix", 
      "suffix", 
      "initial_value", 
      "overflow", 
      "little_endian", 
      "allow_wraparound", 
      "disable_shortcut"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "1", 
      "0", 
      "False", 
      "False", 
      "deprecated"
    ], 
    "filename": "scripts/common/Lib/Crypto/Util/Counter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.tobytes

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Crypto.Util.Counter.tostr

- Kind: function
- Signature: (bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Crypto/Util/py3compat.py", 
    "first_line": 81, 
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

- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.close (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.flush (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.getvalue (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.isatty (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.next (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.read (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.readline (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.readlines (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.seek (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.tell (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.truncate (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.write (Runtime class dictionary)
- Crypto.Util.Counter.BytesIO — DECLARES_METHOD → Crypto.Util.Counter.BytesIO.writelines (Runtime class dictionary)
- Crypto.Util.Counter.DisableShortcut_DeprecationWarning — INHERITS → Crypto.pct_warnings.CryptoDeprecationWarning (Runtime class __bases__)
- Crypto.Util.Counter — IMPORTS → Crypto.Util._counter (Runtime module namespace reference)
- Crypto.Util.Counter — IMPORTS → struct (Runtime module namespace reference)
- Crypto.Util.Counter — IMPORTS → sys (Runtime module namespace reference)
- Crypto.Util.Counter — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:52Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 18 relationships.
