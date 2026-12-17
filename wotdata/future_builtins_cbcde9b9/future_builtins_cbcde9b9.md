# future.builtins runtime API

- Module: future.builtins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:28Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### future.builtins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "PY3", 
    "ascii", 
    "bytes", 
    "chr", 
    "dict", 
    "filter", 
    "hex", 
    "input", 
    "int", 
    "isinstance", 
    "iterators", 
    "list", 
    "map", 
    "max", 
    "min", 
    "misc", 
    "new_min_max", 
    "newnext", 
    "newround", 
    "newsuper", 
    "next", 
    "object", 
    "oct", 
    "open", 
    "pow", 
    "range", 
    "round", 
    "str", 
    "super", 
    "utils", 
    "zip"
  ]
}

### future.builtins.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.builtins.ascii

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ascii(object) -> string

Return the same as repr().  In Python 3.x, the repr() result will
contain printable characters unescaped, while the ascii() result
will have such characters backslash-escaped.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ascii(object) -> string\n\nReturn the same as repr().  In Python 3.x, the repr() result will\ncontain printable characters unescaped, while the ascii() result\nwill have such characters backslash-escaped.", 
    "kind": "native_callable"
  }
}

### future.builtins.bytes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "fromhex", 
    "index", 
    "join", 
    "lower", 
    "maketrans", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "unorderable_err", 
    "upper"
  ], 
  "bases": [
    "__builtin__.str"
  ]
}

### future.builtins.bytes.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "utf-8", 
      "strict"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.bytes.encode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### future.builtins.bytes.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.fromhex

- Kind: method
- Signature: (cls, string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "string"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.bytes.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.join

- Kind: method
- Signature: (self, iterable_of_bytes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable_of_bytes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.bytes.lower

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.bytes.maketrans

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.rindex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.rstrip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keepends"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newbytes.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.bytes.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.strip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.bytes.upper

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.bytes", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.chr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "unichr(i) -> Unicode character\n\nReturn a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.", 
    "kind": "native_callable"
  }
}

### future.builtins.dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "items", 
    "keys", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### future.builtins.filter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.builtins.hex

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

hex(number) -> string

Return the hexadecimal representation of an integer or long integer.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "hex(number) -> string\n\nReturn the hexadecimal representation of an integer or long integer.", 
    "kind": "native_callable"
  }
}

### future.builtins.input

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

raw_input([prompt]) -> string

Read a string from standard input.  The trailing newline is stripped.
If the user hits EOF (Unix: Ctl-D, Windows: Ctl-Z+Return), raise EOFError.
On Unix, GNU readline is used if enabled.  The prompt string, if given,
is printed without a trailing newline before reading.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "raw_input([prompt]) -> string\n\nRead a string from standard input.  The trailing newline is stripped.\nIf the user hits EOF (Unix: Ctl-D, Windows: Ctl-Z+Return), raise EOFError.\nOn Unix, GNU readline is used if enabled.  The prompt string, if given,\nis printed without a trailing newline before reading.", 
    "kind": "native_callable"
  }
}

### future.builtins.int

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_bytes", 
    "to_bytes"
  ], 
  "bases": [
    "__builtin__.long"
  ]
}

### future.builtins.int.from_bytes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.int", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "mybytes", 
      "byteorder", 
      "signed"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "big", 
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newint.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.int.to_bytes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.int", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "length", 
      "byteorder", 
      "signed"
    ], 
    "code_flags": 8259, 
    "defaults": [
      "big", 
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newint.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.isinstance

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isinstance(object, class-or-type-or-tuple) -> bool

Return whether an object is an instance of a class or of a subclass thereof.
With a type as second argument, return whether that is the object's type.
The form using a tuple, isinstance(x, (A, B, ...)), is a shortcut for
isinstance(x, A) or isinstance(x, B) or ... (etc.).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isinstance(object, class-or-type-or-tuple) -> bool\n\nReturn whether an object is an instance of a class or of a subclass thereof.\nWith a type as second argument, return whether that is the object's type.\nThe form using a tuple, isinstance(x, (A, B, ...)), is a shortcut for\nisinstance(x, A) or isinstance(x, B) or ... (etc.).", 
    "kind": "native_callable"
  }
}

### future.builtins.list

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "copy"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### future.builtins.list.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.list", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newlist.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.list.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.list", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newlist.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.builtins.max

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/new_min_max.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.min

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/new_min_max.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.next

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "iterator", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newnext.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.object

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.builtins.object.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.object", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newobject.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.oct

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

oct(number) -> string

Return the octal representation of an integer or long integer.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "oct(number) -> string\n\nReturn the octal representation of an integer or long integer.", 
    "kind": "native_callable"
  }
}

### future.builtins.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Open file and return a stream.  Raise IOError upon failure.

file is either a text or byte string giving the name (and the path
if the file isn't in the current working directory) of the file to
be opened or an integer file descriptor of the file to be
wrapped. (If a file descriptor is given, it is closed when the
returned I/O object is closed, unless closefd is set to False.)

mode is an optional string that specifies the mode in which the file
is opened. It defaults to 'r' which means open for reading in text
mode.  Other common values are 'w' for writing (truncating the file if
it already exists), and 'a' for appending (which on some Unix systems,
means that all writes append to the end of the file regardless of the
current seek position). In text mode, if encoding is not specified the
encoding used is platform dependent. (For reading and writing raw
bytes use binary mode and leave encoding unspecified.) The available
modes are:

========= ===============================================================
Character Meaning
--------- ---------------------------------------------------------------
'r'       open for reading (default)
'w'       open for writing, truncating the file first
'a'       open for writing, appending to the end of the file if it exists
'b'       binary mode
't'       text mode (default)
'+'       open a disk file for updating (reading and writing)
'U'       universal newline mode (for backwards compatibility; unneeded
          for new code)
========= ===============================================================

The default mode is 'rt' (open for reading text). For binary random
access, the mode 'w+b' opens and truncates the file to 0 bytes, while
'r+b' opens the file without truncation.

Python distinguishes between files opened in binary and text modes,
even when the underlying operating system doesn't. Files opened in
binary mode (appending 'b' to the mode argument) return contents as
bytes objects without any decoding. In text mode (the 

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Open file and return a stream.  Raise IOError upon failure.\n\nfile is either a text or byte string giving the name (and the path\nif the file isn't in the current working directory) of the file to\nbe opened or an integer file descriptor of the file to be\nwrapped. (If a file descriptor is given, it is closed when the\nreturned I/O object is closed, unless closefd is set to False.)\n\nmode is an optional string that specifies the mode in which the file\nis opened. It defaults to 'r' which means open for reading in text\nmode.  Other common values are 'w' for writing (truncating the file if\nit already exists), and 'a' for appending (which on some Unix systems,\nmeans that all writes append to the end of the file regardless of the\ncurrent seek position). In text mode, if encoding is not specified the\nencoding used is platform dependent. (For reading and writing raw\nbytes use binary mode and leave encoding unspecified.) The available\nmodes are:\n\n========= ===============================================================\nCharacter Meaning\n--------- ---------------------------------------------------------------\n'r'       open for reading (default)\n'w'       open for writing, truncating the file first\n'a'       open for writing, appending to the end of the file if it exists\n'b'       binary mode\n't'       text mode (default)\n'+'       open a disk file for updating (reading and writing)\n'U'       universal newline mode (for backwards compatibility; unneeded\n          for new code)\n========= ===============================================================\n\nThe default mode is 'rt' (open for reading text). For binary random\naccess, the mode 'w+b' opens and truncates the file to 0 bytes, while\n'r+b' opens the file without truncation.\n\nPython distinguishes between files opened in binary and text modes,\neven when the underlying operating system doesn't. Files opened in\nbinary mode (appending 'b' to the mode argument) return contents as\nbytes objects without any decoding. In text mode (the ", 
    "kind": "native_callable"
  }
}

### future.builtins.pow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/misc.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### future.builtins.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.range"
}

### future.builtins.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.range"
}

### future.builtins.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.range"
}

### future.builtins.round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "ndigits"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newround.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.str

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

### future.builtins.str.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### future.builtins.str.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "utf-8", 
      "strict"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.str.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.str.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.str.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.str.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.str.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.str.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keepends"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.str.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90143, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/__init__.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### future.builtins.str.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.builtins.str", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "table"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newstr.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.super

- Kind: function
- Signature: (typ=<object object at 0x0000000043C98BB0>, type_or_obj=<object object at 0x0000000043C98BB0>, framedepth=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "typ", 
      "type_or_obj", 
      "framedepth"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.object>", 
      "<default:__builtin__.object>", 
      "1"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newsuper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.builtins.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.decode (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.encode (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.endswith (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.find (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.fromhex (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.index (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.join (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.lower (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.maketrans (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.partition (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.replace (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.rfind (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.rindex (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.rpartition (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.rsplit (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.rstrip (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.split (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.splitlines (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.startswith (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.strip (Runtime class dictionary)
- future.builtins.bytes — DECLARES_METHOD → future.builtins.bytes.upper (Runtime class dictionary)
- future.builtins.bytes — INHERITS → __builtin__.str (Runtime class __bases__)
- future.builtins.dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- future.builtins.filter — INHERITS → __builtin__.object (Runtime class __bases__)
- future.builtins.int — DECLARES_METHOD → future.builtins.int.from_bytes (Runtime class dictionary)
- future.builtins.int — DECLARES_METHOD → future.builtins.int.to_bytes (Runtime class dictionary)
- future.builtins.int — INHERITS → __builtin__.long (Runtime class __bases__)
- future.builtins.list — DECLARES_METHOD → future.builtins.list.clear (Runtime class dictionary)
- future.builtins.list — DECLARES_METHOD → future.builtins.list.copy (Runtime class dictionary)
- future.builtins.list — INHERITS → __builtin__.list (Runtime class __bases__)
- future.builtins.map — INHERITS → __builtin__.object (Runtime class __bases__)
- future.builtins.object — DECLARES_METHOD → future.builtins.object.next (Runtime class dictionary)
- future.builtins.object — INHERITS → __builtin__.object (Runtime class __bases__)
- future.builtins.range — DECLARES_METHOD → future.builtins.range._newrange__getitem_slice (Runtime class dictionary)
- future.builtins.range — DECLARES_METHOD → future.builtins.range.count (Runtime class dictionary)
- future.builtins.range — DECLARES_METHOD → future.builtins.range.index (Runtime class dictionary)
- future.builtins.range — DECLARES_PROPERTY → future.builtins.range.start (Runtime property descriptor)
- future.builtins.range — DECLARES_PROPERTY → future.builtins.range.step (Runtime property descriptor)
- future.builtins.range — DECLARES_PROPERTY → future.builtins.range.stop (Runtime property descriptor)
- future.builtins.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.decode (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.encode (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.endswith (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.find (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.format_map (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.index (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.isidentifier (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.isprintable (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.join (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.maketrans (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.partition (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.replace (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.rfind (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.rpartition (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.rsplit (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.split (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.splitlines (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.startswith (Runtime class dictionary)
- future.builtins.str — DECLARES_METHOD → future.builtins.str.translate (Runtime class dictionary)
- future.builtins.str — INHERITS → __builtin__.unicode (Runtime class __bases__)
- future.builtins.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- future.builtins — IMPORTS → future.builtins.iterators (Runtime module namespace reference)
- future.builtins — IMPORTS → future.builtins.misc (Runtime module namespace reference)
- future.builtins — IMPORTS → future.builtins.new_min_max (Runtime module namespace reference)
- future.builtins — IMPORTS → future.builtins.newnext (Runtime module namespace reference)
- future.builtins — IMPORTS → future.builtins.newround (Runtime module namespace reference)
- future.builtins — IMPORTS → future.builtins.newsuper (Runtime module namespace reference)
- future.builtins — IMPORTS → future.utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:28Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 68 relationships.
