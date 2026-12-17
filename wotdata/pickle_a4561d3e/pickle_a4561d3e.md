# pickle runtime API

- Module: pickle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:19Z
- Symbols: 196
- Resources: 0

## Runtime symbols

### pickle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 125, 
  "attribute_names": [
    "APPEND", 
    "APPENDS", 
    "BINFLOAT", 
    "BINGET", 
    "BININT", 
    "BININT1", 
    "BININT2", 
    "BINPERSID", 
    "BINPUT", 
    "BINSTRING", 
    "BINUNICODE", 
    "BUILD", 
    "BooleanType", 
    "BufferType", 
    "BuiltinFunctionType", 
    "BuiltinMethodType", 
    "ClassType", 
    "CodeType", 
    "ComplexType", 
    "DICT", 
    "DUP", 
    "DictProxyType", 
    "DictType", 
    "DictionaryType", 
    "EMPTY_DICT", 
    "EMPTY_LIST", 
    "EMPTY_TUPLE", 
    "EXT1", 
    "EXT2", 
    "EXT4", 
    "EllipsisType", 
    "FALSE", 
    "FLOAT", 
    "FileType", 
    "FloatType", 
    "FrameType", 
    "FunctionType", 
    "GET", 
    "GLOBAL", 
    "GeneratorType", 
    "GetSetDescriptorType", 
    "HIGHEST_PROTOCOL", 
    "INST", 
    "INT", 
    "InstanceType", 
    "IntType", 
    "LIST", 
    "LONG", 
    "LONG1", 
    "LONG4", 
    "LONG_BINGET", 
    "LONG_BINPUT", 
    "LambdaType", 
    "ListType", 
    "LongType", 
    "MARK", 
    "MemberDescriptorType", 
    "MethodType", 
    "ModuleType", 
    "NEWFALSE", 
    "NEWOBJ", 
    "NEWTRUE", 
    "NONE", 
    "NoneType", 
    "NotImplementedType", 
    "OBJ", 
    "ObjectType", 
    "PERSID", 
    "POP", 
    "POP_MARK", 
    "PROTO", 
    "PUT", 
    "PickleError", 
    "Pickler", 
    "PicklingError", 
    "PyStringMap", 
    "REDUCE", 
    "SETITEM", 
    "SETITEMS", 
    "SHORT_BINSTRING", 
    "STOP", 
    "STRING", 
    "SliceType", 
    "StringIO", 
    "StringType", 
    "StringTypes", 
    "TRUE", 
    "TUPLE", 
    "TUPLE1", 
    "TUPLE2", 
    "TUPLE3", 
    "TracebackType", 
    "TupleType", 
    "TypeType", 
    "UNICODE", 
    "UnboundMethodType", 
    "UnicodeType", 
    "Unpickler", 
    "UnpicklingError", 
    "XRangeType", 
    "_EmptyClass", 
    "_Stop", 
    "_binascii", 
    "_extension_cache", 
    "_extension_registry", 
    "_inverted_registry", 
    "_keep_alive", 
    "_test", 
    "_tuplesize2code", 
    "classmap", 
    "compatible_formats", 
    "decode_long", 
    "dispatch_table", 
    "dump", 
    "dumps", 
    "encode_long", 
    "format_version", 
    "load", 
    "loads", 
    "marshal", 
    "mloads", 
    "re", 
    "struct", 
    "sys", 
    "whichmodule"
  ]
}

### pickle.APPEND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.APPENDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BINFLOAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BINGET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BININT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BININT1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BININT2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BINPERSID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BINPUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BINSTRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BINUNICODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BUILD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.BooleanType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

bool(x) -> bool

Returns True when the argument x is true, False otherwise.
The builtins True and False are the only two instances of the class bool.
The class bool is a subclass of the class int, and cannot be subclassed.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.int"
  ]
}

### pickle.BufferType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

buffer(object [, offset[, size]])

Create a new buffer object which references the given object.
The buffer will reference a slice of the target object from the
start of the object (or at the specified offset). The slice will
extend to the end of the target object (or with the specified size).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.BuiltinFunctionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<attribute '__doc__' of 'builtin_function_or_method' objects>

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.BuiltinMethodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<attribute '__doc__' of 'builtin_function_or_method' objects>

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.ClassType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

classobj(name, bases, dict)

Create a class object.  The name must be a string; the second argument
a tuple of classes, and the third a dictionary.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.CodeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

code(argcount, nlocals, stacksize, flags, codestring, constants, names,
      varnames, filename, name, firstlineno, lnotab[, freevars[, cellvars]])

Create a code object.  Not for the faint of heart.

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "co_argcount", 
    "co_cellvars", 
    "co_code", 
    "co_consts", 
    "co_filename", 
    "co_firstlineno", 
    "co_flags", 
    "co_freevars", 
    "co_lnotab", 
    "co_name", 
    "co_names", 
    "co_nlocals", 
    "co_stacksize", 
    "co_varnames"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.ComplexType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

complex(real[, imag]) -> complex number

Create a complex number from a real part and an optional imaginary part.
This is equivalent to (real + imag*1j) where imag defaults to 0.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "conjugate", 
    "imag", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.DICT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.DUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.DictProxyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.DictType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

dict() -> new empty dictionary
dict(mapping) -> new dictionary initialized from a mapping object's
    (key, value) pairs
dict(iterable) -> new dictionary initialized as if via:
    d = {}
    for k, v in iterable:
        d[k] = v
dict(**kwargs) -> new dictionary initialized with the name=value pairs
    in the keyword argument list.  For example:  dict(one=1, two=2)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.DictionaryType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

dict() -> new empty dictionary
dict(mapping) -> new dictionary initialized from a mapping object's
    (key, value) pairs
dict(iterable) -> new dictionary initialized as if via:
    d = {}
    for k, v in iterable:
        d[k] = v
dict(**kwargs) -> new dictionary initialized with the name=value pairs
    in the keyword argument list.  For example:  dict(one=1, two=2)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.EMPTY_DICT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.EMPTY_LIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.EMPTY_TUPLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.EXT1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.EXT2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.EXT4

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.EllipsisType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.FALSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.FLOAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.FileType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

file(name[, mode[, buffering]]) -> file object

Open a file.  The mode can be 'r', 'w' or 'a' for reading (default),
writing or appending.  The file will be created if it doesn't exist
when opened for writing or appending; it will be truncated when
opened for writing.  Add a 'b' to the mode for binary files.
Add a '+' to the mode to allow simultaneous reading and writing.
If the buffering argument is given, 0 means unbuffered, 1 means line
buffered, and larger numbers specify the buffer size.  The preferred way
to open a file is with the builtin open() function.
Add a 'U' to mode to open the file for input with universal newline
support.  Any line ending in the input file will be seen as a '\n'
in Python.  Also, a file so opened gains the attribute 'newlines';
the value for this attribute is one of None (no newline read yet),
'\r', '\n', '\r\n' or a tuple containing all the newline types seen.

'U' cannot be combined with 'w' or '+' mode.


Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "close", 
    "closed", 
    "encoding", 
    "errors", 
    "fileno", 
    "flush", 
    "isatty", 
    "mode", 
    "name", 
    "newlines", 
    "next", 
    "read", 
    "readinto", 
    "readline", 
    "readlines", 
    "seek", 
    "softspace", 
    "tell", 
    "truncate", 
    "write", 
    "writelines", 
    "xreadlines"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.FloatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

float(x) -> floating point number

Convert a string or number to a floating point number, if possible.

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_integer_ratio", 
    "conjugate", 
    "fromhex", 
    "hex", 
    "imag", 
    "is_integer", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.FrameType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "f_back", 
    "f_builtins", 
    "f_code", 
    "f_exc_traceback", 
    "f_exc_type", 
    "f_exc_value", 
    "f_globals", 
    "f_lasti", 
    "f_lineno", 
    "f_locals", 
    "f_restricted", 
    "f_trace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.FunctionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

function(code, globals[, name[, argdefs[, closure]]])

Create a function object from a code object and a dictionary.
The optional name string overrides the name from the code object.
The optional argdefs tuple specifies the default argument values.
The optional closure tuple supplies the bindings for free variables.

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "func_closure", 
    "func_code", 
    "func_defaults", 
    "func_dict", 
    "func_doc", 
    "func_globals", 
    "func_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.GET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.GLOBAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.GeneratorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "close", 
    "gi_code", 
    "gi_frame", 
    "gi_running", 
    "next", 
    "send", 
    "throw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.GetSetDescriptorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<attribute '__doc__' of 'getset_descriptor' objects>

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.HIGHEST_PROTOCOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### pickle.INST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.INT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.InstanceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instance(class[, dict])

Create an instance without calling its __init__() method.
The class must be a classic class.
If present, dict must be a dictionary or None.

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

### pickle.IntType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.LIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.LONG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.LONG1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.LONG4

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.LONG_BINGET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.LONG_BINPUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.LambdaType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

function(code, globals[, name[, argdefs[, closure]]])

Create a function object from a code object and a dictionary.
The optional name string overrides the name from the code object.
The optional argdefs tuple specifies the default argument values.
The optional closure tuple supplies the bindings for free variables.

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "func_closure", 
    "func_code", 
    "func_defaults", 
    "func_dict", 
    "func_doc", 
    "func_globals", 
    "func_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.ListType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

list() -> new empty list
list(iterable) -> new list initialized from iterable's items

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "append", 
    "count", 
    "extend", 
    "index", 
    "insert", 
    "pop", 
    "remove", 
    "reverse", 
    "sort"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.LongType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.MARK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.MemberDescriptorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<attribute '__doc__' of 'member_descriptor' objects>

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.MethodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instancemethod(function, instance, class)

Create an instance method object.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "im_class", 
    "im_func", 
    "im_self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.ModuleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

module(name[, doc])

Create a module object.
The name must be a string; the optional doc argument can have any type.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.NEWFALSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.NEWOBJ

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.NEWTRUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.NONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.NoneType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.NotImplementedType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.OBJ

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.ObjectType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

The most base type

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### pickle.PERSID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.POP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.POP_MARK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.PROTO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.PUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.PickleError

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

### pickle.Pickler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_BATCHSIZE", 
    "_batch_appends", 
    "_batch_setitems", 
    "clear_memo", 
    "dispatch", 
    "dump", 
    "get", 
    "memoize", 
    "persistent_id", 
    "put", 
    "save", 
    "save_bool", 
    "save_dict", 
    "save_empty_tuple", 
    "save_float", 
    "save_global", 
    "save_inst", 
    "save_int", 
    "save_list", 
    "save_long", 
    "save_none", 
    "save_pers", 
    "save_reduce", 
    "save_string", 
    "save_tuple", 
    "save_unicode"
  ], 
  "bases": []
}

### pickle.Pickler._batch_appends

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler._batch_setitems

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.clear_memo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.dump

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "pack"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.memoize

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.persistent_id

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.put

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "pack"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_bool

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_dict

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_empty_tuple

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_float

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "obj", 
      "pack"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_global

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "obj", 
      "name", 
      "pack"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_inst

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_int

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "obj", 
      "pack"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_list

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_long

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "obj", 
      "pack"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_none

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_pers

- Kind: method
- Signature: (self, pid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pid"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_reduce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "func", 
      "args", 
      "state", 
      "listitems", 
      "dictitems", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_string

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "obj", 
      "pack"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_tuple

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Pickler.save_unicode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Pickler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "obj", 
      "pack"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.PicklingError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pickle.PickleError"
  ]
}

### pickle.PyStringMap

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### pickle.REDUCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.SETITEM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.SETITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.SHORT_BINSTRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.STOP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.SliceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

slice(stop)
slice(start, stop[, step])

Create a slice object.  This is used for extended slicing (e.g. a[0:10:2]).

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "indices", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.StringIO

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

### pickle.StringType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdigit", 
    "islower", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### pickle.TRUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.TUPLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.TUPLE1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.TUPLE2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.TUPLE3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.TracebackType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "tb_frame", 
    "tb_lasti", 
    "tb_lineno", 
    "tb_next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.TupleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

tuple() -> empty tuple
tuple(iterable) -> tuple initialized from iterable's items

If the argument is a tuple, the return value is the same object.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "count", 
    "index"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.TypeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.UNICODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.UnboundMethodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instancemethod(function, instance, class)

Create an instance method object.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "im_class", 
    "im_func", 
    "im_self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle.UnicodeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### pickle.Unpickler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "_instantiate", 
    "dispatch", 
    "find_class", 
    "get_extension", 
    "load", 
    "load_append", 
    "load_appends", 
    "load_binfloat", 
    "load_binget", 
    "load_binint", 
    "load_binint1", 
    "load_binint2", 
    "load_binpersid", 
    "load_binput", 
    "load_binstring", 
    "load_binunicode", 
    "load_build", 
    "load_dict", 
    "load_dup", 
    "load_empty_dictionary", 
    "load_empty_list", 
    "load_empty_tuple", 
    "load_eof", 
    "load_ext1", 
    "load_ext2", 
    "load_ext4", 
    "load_false", 
    "load_float", 
    "load_get", 
    "load_global", 
    "load_inst", 
    "load_int", 
    "load_list", 
    "load_long", 
    "load_long1", 
    "load_long4", 
    "load_long_binget", 
    "load_long_binput", 
    "load_mark", 
    "load_newobj", 
    "load_none", 
    "load_obj", 
    "load_persid", 
    "load_pop", 
    "load_pop_mark", 
    "load_proto", 
    "load_put", 
    "load_reduce", 
    "load_setitem", 
    "load_setitems", 
    "load_short_binstring", 
    "load_stop", 
    "load_string", 
    "load_true", 
    "load_tuple", 
    "load_tuple1", 
    "load_tuple2", 
    "load_tuple3", 
    "load_unicode", 
    "marker"
  ], 
  "bases": []
}

### pickle.Unpickler._instantiate

- Kind: method
- Signature: (self, klass, k)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "klass", 
      "k"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.find_class

- Kind: method
- Signature: (self, module, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "module", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.get_extension

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_append

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_appends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_binfloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unpack"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_binget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_binint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_binint1

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_binint2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_binpersid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_binput

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_binstring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_binunicode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_build

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_dict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_dup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_empty_dictionary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_empty_list

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_empty_tuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_eof

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_ext1

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_ext2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_ext4

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_false

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_float

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_global

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_inst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_int

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_list

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_long

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_long1

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_long4

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_long_binget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_long_binput

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_mark

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_newobj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_none

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_obj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_persid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_pop_mark

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_proto

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_put

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_setitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_setitems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_short_binstring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_true

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_tuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_tuple1

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_tuple2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_tuple3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.load_unicode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.Unpickler.marker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pickle.Unpickler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.UnpicklingError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pickle.PickleError"
  ]
}

### pickle.XRangeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pickle._EmptyClass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### pickle._Stop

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

### pickle._keep_alive

- Kind: function
- Signature: (x, memo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "memo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle._test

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
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.decode_long

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.dump

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "obj", 
      "file", 
      "protocol"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.dumps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "obj", 
      "protocol"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.encode_long

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.format_version

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pickle.load

- Kind: function
- Signature: (file)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.loads

- Kind: function
- Signature: (str)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "str"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 1386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pickle.mloads

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loads(string)

Convert the string to a value. If no valid value is found, raise
EOFError, ValueError or TypeError. Extra characters in the string are
ignored.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loads(string)\n\nConvert the string to a value. If no valid value is found, raise\nEOFError, ValueError or TypeError. Extra characters in the string are\nignored.", 
    "kind": "native_callable"
  }
}

### pickle.whichmodule

- Kind: function
- Signature: (func, funcname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "funcname"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/pickle.py", 
    "first_line": 805, 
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

- pickle.BooleanType — INHERITS → __builtin__.int (Runtime class __bases__)
- pickle.BufferType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.BuiltinFunctionType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.BuiltinMethodType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.ClassType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.CodeType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.ComplexType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.DictProxyType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.DictType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.DictionaryType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.EllipsisType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.FileType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.FloatType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.FrameType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.FunctionType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.GeneratorType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.GetSetDescriptorType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.InstanceType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.IntType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.LambdaType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.ListType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.LongType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.MemberDescriptorType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.MethodType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.ModuleType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.NoneType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.NotImplementedType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.PickleError — INHERITS → exceptions.Exception (Runtime class __bases__)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler._batch_appends (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler._batch_setitems (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.clear_memo (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.dump (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.get (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.memoize (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.persistent_id (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.put (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_bool (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_dict (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_empty_tuple (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_float (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_global (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_inst (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_int (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_list (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_long (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_none (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_pers (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_reduce (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_string (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_tuple (Runtime class dictionary)
- pickle.Pickler — DECLARES_METHOD → pickle.Pickler.save_unicode (Runtime class dictionary)
- pickle.PicklingError — INHERITS → pickle.PickleError (Runtime class __bases__)
- pickle.SliceType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.StringType — INHERITS → __builtin__.basestring (Runtime class __bases__)
- pickle.TracebackType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.TupleType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.TypeType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.UnboundMethodType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle.UnicodeType — INHERITS → __builtin__.basestring (Runtime class __bases__)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler._instantiate (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.find_class (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.get_extension (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_append (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_appends (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_binfloat (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_binget (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_binint (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_binint1 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_binint2 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_binpersid (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_binput (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_binstring (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_binunicode (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_build (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_dict (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_dup (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_empty_dictionary (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_empty_list (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_empty_tuple (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_eof (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_ext1 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_ext2 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_ext4 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_false (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_float (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_get (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_global (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_inst (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_int (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_list (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_long (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_long1 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_long4 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_long_binget (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_long_binput (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_mark (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_newobj (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_none (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_obj (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_persid (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_pop (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_pop_mark (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_proto (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_put (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_reduce (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_setitem (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_setitems (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_short_binstring (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_stop (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_string (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_true (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_tuple (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_tuple1 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_tuple2 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_tuple3 (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.load_unicode (Runtime class dictionary)
- pickle.Unpickler — DECLARES_METHOD → pickle.Unpickler.marker (Runtime class dictionary)
- pickle.UnpicklingError — INHERITS → pickle.PickleError (Runtime class __bases__)
- pickle.XRangeType — INHERITS → __builtin__.object (Runtime class __bases__)
- pickle._Stop — INHERITS → exceptions.Exception (Runtime class __bases__)
- pickle — IMPORTS → binascii (Runtime module namespace reference)
- pickle — IMPORTS → marshal (Runtime module namespace reference)
- pickle — IMPORTS → re (Runtime module namespace reference)
- pickle — IMPORTS → struct (Runtime module namespace reference)
- pickle — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:19Z | runtime_introspection | Read-only REPL inventory: 196 symbols and 127 relationships.
