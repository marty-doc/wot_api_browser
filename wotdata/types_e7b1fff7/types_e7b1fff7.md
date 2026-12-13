# types runtime API

- Module: types
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:19Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### types

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BooleanType", 
    "BufferType", 
    "BuiltinFunctionType", 
    "BuiltinMethodType", 
    "ClassType", 
    "CodeType", 
    "ComplexType", 
    "DictProxyType", 
    "DictType", 
    "DictionaryType", 
    "EllipsisType", 
    "FileType", 
    "FloatType", 
    "FrameType", 
    "FunctionType", 
    "GeneratorType", 
    "GetSetDescriptorType", 
    "InstanceType", 
    "IntType", 
    "LambdaType", 
    "ListType", 
    "LongType", 
    "MemberDescriptorType", 
    "MethodType", 
    "ModuleType", 
    "NoneType", 
    "NotImplementedType", 
    "ObjectType", 
    "SliceType", 
    "StringType", 
    "StringTypes", 
    "TracebackType", 
    "TupleType", 
    "TypeType", 
    "UnboundMethodType", 
    "UnicodeType", 
    "XRangeType"
  ]
}

### types.BooleanType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

bool(x) -> bool

Returns True when the argument x is true, False otherwise.
The builtins True and False are the only two instances of the class bool.
The class bool is a subclass of the class int, and cannot be subclassed.

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.int"
  ]
}

### types.BufferType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

buffer(object [, offset[, size]])

Create a new buffer object which references the given object.
The buffer will reference a slice of the target object from the
start of the object (or at the specified offset). The slice will
extend to the end of the target object (or with the specified size).

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.BuiltinFunctionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<attribute '__doc__' of 'builtin_function_or_method' objects>

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.BuiltinMethodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<attribute '__doc__' of 'builtin_function_or_method' objects>

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.ClassType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

classobj(name, bases, dict)

Create a class object.  The name must be a string; the second argument
a tuple of classes, and the third a dictionary.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.CodeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

code(argcount, nlocals, stacksize, flags, codestring, constants, names,
      varnames, filename, name, firstlineno, lnotab[, freevars[, cellvars]])

Create a code object.  Not for the faint of heart.

Attributes JSON:
{
  "attribute_count": 26, 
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

### types.ComplexType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

complex(real[, imag]) -> complex number

Create a complex number from a real part and an optional imaginary part.
This is equivalent to (real + imag*1j) where imag defaults to 0.

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "conjugate", 
    "imag", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.DictProxyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### types.DictType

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
  "attribute_count": 38, 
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

### types.DictionaryType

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
  "attribute_count": 38, 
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

### types.EllipsisType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.FileType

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
  "attribute_count": 32, 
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

### types.FloatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

float(x) -> floating point number

Convert a string or number to a floating point number, if possible.

Attributes JSON:
{
  "attribute_count": 50, 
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

### types.FrameType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### types.FunctionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

function(code, globals[, name[, argdefs[, closure]]])

Create a function object from a code object and a dictionary.
The optional name string overrides the name from the code object.
The optional argdefs tuple specifies the default argument values.
The optional closure tuple supplies the bindings for free variables.

Attributes JSON:
{
  "attribute_count": 22, 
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

### types.GeneratorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### types.GetSetDescriptorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<attribute '__doc__' of 'getset_descriptor' objects>

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.InstanceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instance(class[, dict])

Create an instance without calling its __init__() method.
The class must be a classic class.
If present, dict must be a dictionary or None.

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.IntType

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
  "attribute_count": 56, 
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

### types.LambdaType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

function(code, globals[, name[, argdefs[, closure]]])

Create a function object from a code object and a dictionary.
The optional name string overrides the name from the code object.
The optional argdefs tuple specifies the default argument values.
The optional closure tuple supplies the bindings for free variables.

Attributes JSON:
{
  "attribute_count": 22, 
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

### types.ListType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

list() -> new empty list
list(iterable) -> new list initialized from iterable's items

Attributes JSON:
{
  "attribute_count": 37, 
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

### types.LongType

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
  "attribute_count": 57, 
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

### types.MemberDescriptorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<attribute '__doc__' of 'member_descriptor' objects>

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.MethodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instancemethod(function, instance, class)

Create an instance method object.

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "im_class", 
    "im_func", 
    "im_self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.ModuleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

module(name[, doc])

Create a module object.
The name must be a string; the optional doc argument can have any type.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.NoneType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.NotImplementedType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.ObjectType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

The most base type

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [], 
  "bases": []
}

### types.SliceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

slice(stop)
slice(start, stop[, step])

Create a slice object.  This is used for extended slicing (e.g. a[0:10:2]).

Attributes JSON:
{
  "attribute_count": 11, 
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

### types.StringType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

Attributes JSON:
{
  "attribute_count": 64, 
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

### types.TracebackType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### types.TupleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

tuple() -> empty tuple
tuple(iterable) -> tuple initialized from iterable's items

If the argument is a tuple, the return value is the same object.

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "count", 
    "index"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.TypeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.UnboundMethodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instancemethod(function, instance, class)

Create an instance method object.

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "im_class", 
    "im_func", 
    "im_self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.UnicodeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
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

### types.XRangeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- types.BooleanType — INHERITS → __builtin__.int (Runtime class __bases__)
- types.BufferType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.BuiltinFunctionType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.BuiltinMethodType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.ClassType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.CodeType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.ComplexType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.DictProxyType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.DictType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.DictionaryType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.EllipsisType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.FileType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.FloatType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.FrameType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.FunctionType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.GeneratorType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.GetSetDescriptorType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.InstanceType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.IntType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.LambdaType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.ListType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.LongType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.MemberDescriptorType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.MethodType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.ModuleType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.NoneType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.NotImplementedType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.SliceType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.StringType — INHERITS → __builtin__.basestring (Runtime class __bases__)
- types.TracebackType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.TupleType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.TypeType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.UnboundMethodType — INHERITS → __builtin__.object (Runtime class __bases__)
- types.UnicodeType — INHERITS → __builtin__.basestring (Runtime class __bases__)
- types.XRangeType — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:48Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 35 relationships.
