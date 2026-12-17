# dumbdbm runtime API

- Module: dumbdbm
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:23Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### dumbdbm

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "UserDict", 
    "_BLOCKSIZE", 
    "_Database", 
    "_open", 
    "_os", 
    "error", 
    "open"
  ]
}

### dumbdbm._BLOCKSIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dumbdbm._Database

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_addkey", 
    "_addval", 
    "_chmod", 
    "_commit", 
    "_open", 
    "_os", 
    "_setval", 
    "_update", 
    "close", 
    "has_key", 
    "iterkeys", 
    "keys", 
    "sync"
  ], 
  "bases": [
    "UserDict.DictMixin"
  ]
}

### dumbdbm._Database._addkey

- Kind: method
- Signature: (self, key, pos_and_siz_pair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "pos_and_siz_pair"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database._addval

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database._chmod

- Kind: method
- Signature: (self, file)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database._commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database._open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

open(name[, mode[, buffering]]) -> file object

Open a file using the file() type, returns a file object.  This is the
preferred way to open a file.  See file.__doc__ for further information.

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "open(name[, mode[, buffering]]) -> file object\n\nOpen a file using the file() type, returns a file object.  This is the\npreferred way to open a file.  See file.__doc__ for further information.", 
    "kind": "native_callable"
  }
}

### dumbdbm._Database._setval

- Kind: method
- Signature: (self, pos, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "val"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._Database.sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dumbdbm._Database", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dumbdbm._open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

open(name[, mode[, buffering]]) -> file object

Open a file using the file() type, returns a file object.  This is the
preferred way to open a file.  See file.__doc__ for further information.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "open(name[, mode[, buffering]]) -> file object\n\nOpen a file using the file() type, returns a file object.  This is the\npreferred way to open a file.  See file.__doc__ for further information.", 
    "kind": "native_callable"
  }
}

### dumbdbm.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

I/O operation failed.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.EnvironmentError"
  ]
}

### dumbdbm.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "file", 
      "flag", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "438"
    ], 
    "filename": "scripts/common/Lib/dumbdbm.py", 
    "first_line": 225, 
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

- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database._addkey (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database._addval (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database._chmod (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database._commit (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database._open (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database._setval (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database._update (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database.close (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database.has_key (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database.iterkeys (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database.keys (Runtime class dictionary)
- dumbdbm._Database — DECLARES_METHOD → dumbdbm._Database.sync (Runtime class dictionary)
- dumbdbm._Database — INHERITS → UserDict.DictMixin (Runtime class __bases__)
- dumbdbm.error — INHERITS → exceptions.EnvironmentError (Runtime class __bases__)
- dumbdbm — IMPORTS → UserDict (Runtime module namespace reference)
- dumbdbm — IMPORTS → os (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:23Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 16 relationships.
