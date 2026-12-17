# shelve runtime API

- Module: shelve
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:18Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### shelve

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BsdDbShelf", 
    "DbfilenameShelf", 
    "Pickler", 
    "Shelf", 
    "StringIO", 
    "Unpickler", 
    "UserDict", 
    "_ClosedDict", 
    "open"
  ]
}

### shelve.BsdDbShelf

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "first", 
    "last", 
    "next", 
    "previous", 
    "set_location"
  ], 
  "bases": [
    "shelve.Shelf"
  ]
}

### shelve.BsdDbShelf.first

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.BsdDbShelf.last

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.BsdDbShelf.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.BsdDbShelf.previous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.BsdDbShelf.set_location

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.BsdDbShelf", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.DbfilenameShelf

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "shelve.Shelf"
  ]
}

### shelve.Pickler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Pickler(file, protocol=0) -- Create a pickler.

This takes a file-like object for writing a pickle data stream.
The optional proto argument tells the pickler to use the given
protocol; supported protocols are 0, 1, 2.  The default
protocol is 0, to be backwards compatible.  (Protocol 0 is the
only protocol that can be written to a file opened in text
mode and read back successfully.  When using a protocol higher
than 0, make sure the file is opened in binary mode, both when
pickling and unpickling.)

Protocol 1 is more efficient than protocol 0; protocol 2 is
more efficient than protocol 1.

Specifying a negative protocol version selects the highest
protocol version supported.  The higher the protocol used, the
more recent the version of Python needed to read the pickle
produced.

The file parameter must have a write() method that accepts a single
string argument.  It can thus be an open file object, a StringIO
object, or any other custom object that meets this interface.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Pickler(file, protocol=0) -- Create a pickler.\n\nThis takes a file-like object for writing a pickle data stream.\nThe optional proto argument tells the pickler to use the given\nprotocol; supported protocols are 0, 1, 2.  The default\nprotocol is 0, to be backwards compatible.  (Protocol 0 is the\nonly protocol that can be written to a file opened in text\nmode and read back successfully.  When using a protocol higher\nthan 0, make sure the file is opened in binary mode, both when\npickling and unpickling.)\n\nProtocol 1 is more efficient than protocol 0; protocol 2 is\nmore efficient than protocol 1.\n\nSpecifying a negative protocol version selects the highest\nprotocol version supported.  The higher the protocol used, the\nmore recent the version of Python needed to read the pickle\nproduced.\n\nThe file parameter must have a write() method that accepts a single\nstring argument.  It can thus be an open file object, a StringIO\nobject, or any other custom object that meets this interface.\n", 
    "kind": "native_callable"
  }
}

### shelve.Shelf

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "close", 
    "get", 
    "has_key", 
    "keys", 
    "sync"
  ], 
  "bases": [
    "UserDict.DictMixin"
  ]
}

### shelve.Shelf.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.Shelf.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.Shelf.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.Shelf.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.Shelf.sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve.Shelf", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shelve.StringIO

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

### shelve.Unpickler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Unpickler(file) -- Create an unpickler.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Unpickler(file) -- Create an unpickler.", 
    "kind": "native_callable"
  }
}

### shelve._ClosedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "closed", 
    "keys"
  ], 
  "bases": [
    "UserDict.DictMixin"
  ]
}

### shelve._ClosedDict.closed

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve._ClosedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### shelve._ClosedDict.keys

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shelve._ClosedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### shelve.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "filename", 
      "flag", 
      "protocol", 
      "writeback"
    ], 
    "code_flags": 67, 
    "defaults": [
      "c", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/Lib/shelve.py", 
    "first_line": 230, 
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

- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.first (Runtime class dictionary)
- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.last (Runtime class dictionary)
- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.next (Runtime class dictionary)
- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.previous (Runtime class dictionary)
- shelve.BsdDbShelf — DECLARES_METHOD → shelve.BsdDbShelf.set_location (Runtime class dictionary)
- shelve.BsdDbShelf — INHERITS → shelve.Shelf (Runtime class __bases__)
- shelve.DbfilenameShelf — INHERITS → shelve.Shelf (Runtime class __bases__)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.close (Runtime class dictionary)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.get (Runtime class dictionary)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.has_key (Runtime class dictionary)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.keys (Runtime class dictionary)
- shelve.Shelf — DECLARES_METHOD → shelve.Shelf.sync (Runtime class dictionary)
- shelve.Shelf — INHERITS → UserDict.DictMixin (Runtime class __bases__)
- shelve._ClosedDict — DECLARES_METHOD → shelve._ClosedDict.closed (Runtime class dictionary)
- shelve._ClosedDict — DECLARES_METHOD → shelve._ClosedDict.keys (Runtime class dictionary)
- shelve._ClosedDict — INHERITS → UserDict.DictMixin (Runtime class __bases__)
- shelve — IMPORTS → UserDict (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:18Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 17 relationships.
