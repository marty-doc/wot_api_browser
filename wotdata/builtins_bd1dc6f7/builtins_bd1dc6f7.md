# builtins runtime API

- Module: builtins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:12Z
- Symbols: 185
- Resources: 0

## Runtime symbols

### builtins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 137, 
  "attribute_names": [
    "ArithmeticError", 
    "AssertionError", 
    "AttributeError", 
    "BaseException", 
    "BufferError", 
    "BytesWarning", 
    "DeprecationWarning", 
    "EOFError", 
    "Ellipsis", 
    "EnvironmentError", 
    "Exception", 
    "False", 
    "FloatingPointError", 
    "FutureWarning", 
    "GeneratorExit", 
    "IOError", 
    "ImportError", 
    "ImportWarning", 
    "IndentationError", 
    "IndexError", 
    "KeyError", 
    "KeyboardInterrupt", 
    "LookupError", 
    "MemoryError", 
    "NameError", 
    "None", 
    "NotImplemented", 
    "NotImplementedError", 
    "OSError", 
    "OverflowError", 
    "PendingDeprecationWarning", 
    "ReferenceError", 
    "RuntimeError", 
    "RuntimeWarning", 
    "StandardError", 
    "StopIteration", 
    "SyntaxError", 
    "SyntaxWarning", 
    "SystemError", 
    "SystemExit", 
    "TabError", 
    "True", 
    "TypeError", 
    "UnboundLocalError", 
    "UnicodeDecodeError", 
    "UnicodeEncodeError", 
    "UnicodeError", 
    "UnicodeTranslateError", 
    "UnicodeWarning", 
    "UserWarning", 
    "ValueError", 
    "Warning", 
    "WindowsError", 
    "ZeroDivisionError", 
    "abs", 
    "absolute_import", 
    "all", 
    "any", 
    "apply", 
    "ascii", 
    "basestring", 
    "bin", 
    "bool", 
    "buffer", 
    "bytearray", 
    "bytes", 
    "callable", 
    "chr", 
    "classmethod", 
    "cmp", 
    "coerce", 
    "compile", 
    "complex", 
    "delattr", 
    "dict", 
    "dir", 
    "divmod", 
    "enumerate", 
    "eval", 
    "execfile", 
    "file", 
    "filter", 
    "float", 
    "format", 
    "frozenset", 
    "getattr", 
    "globals", 
    "hasattr", 
    "hash", 
    "help", 
    "hex", 
    "id", 
    "input", 
    "int", 
    "intern", 
    "isinstance", 
    "issubclass", 
    "iter", 
    "len", 
    "list", 
    "locals", 
    "long", 
    "map", 
    "max", 
    "memoryview", 
    "min", 
    "next", 
    "object", 
    "oct", 
    "open", 
    "ord", 
    "pow", 
    "print", 
    "property", 
    "range", 
    "raw_input", 
    "reduce", 
    "reload", 
    "repr", 
    "reversed", 
    "round", 
    "set", 
    "setattr", 
    "slice", 
    "sorted", 
    "staticmethod", 
    "str", 
    "sum", 
    "super", 
    "sys", 
    "tuple", 
    "type", 
    "unichr", 
    "unicode", 
    "vars", 
    "xrange", 
    "zip"
  ]
}

### builtins.ArithmeticError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for arithmetic errors.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.AssertionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Assertion failed.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.AttributeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attribute not found.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.BaseException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Common base class for all exceptions

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "args", 
    "message"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### builtins.BufferError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Buffer error.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.BytesWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about bytes and bytearray related problems, 
mostly related to comparing to str.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### builtins.DeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about deprecated features.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### builtins.EOFError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Read beyond end of file.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.EnvironmentError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for I/O related errors.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "errno", 
    "filename", 
    "strerror"
  ], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.Exception

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Common base class for all non-exit exceptions.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### builtins.False

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### builtins.FloatingPointError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Floating point operation failed.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

### builtins.FutureWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about constructs that will change semantically
in the future.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### builtins.GeneratorExit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Request that a generator exit.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### builtins.IOError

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

### builtins.ImportError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Import can't find module, or can't find name in module.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.ImportWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about probable mistakes in module imports

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### builtins.IndentationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Improper indentation.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.SyntaxError"
  ]
}

### builtins.IndexError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Sequence index out of range.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.LookupError"
  ]
}

### builtins.KeyError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Mapping key not found.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.LookupError"
  ]
}

### builtins.KeyboardInterrupt

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Program interrupted by user.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### builtins.LookupError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for lookup errors.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.MemoryError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Out of memory.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.NameError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Name not found globally.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.None

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### builtins.NotImplementedError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Method or function hasn't been implemented yet.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.RuntimeError"
  ]
}

### builtins.OSError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OS system call failed.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.EnvironmentError"
  ]
}

### builtins.OverflowError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Result too large to be represented.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

### builtins.PendingDeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about features which will be deprecated
in the future.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### builtins.ReferenceError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Weak ref proxy used after referent went away.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.RuntimeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unspecified run-time error.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.RuntimeWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about dubious runtime behavior.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### builtins.StandardError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for all standard Python exceptions that do not represent
interpreter exiting.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### builtins.StopIteration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Signal the end from iterator.next().

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### builtins.SyntaxError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Invalid syntax.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filename", 
    "lineno", 
    "msg", 
    "offset", 
    "print_file_and_line", 
    "text"
  ], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.SyntaxWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about dubious syntax.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### builtins.SystemError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Internal error in the Python interpreter.

Please report this to the Python maintainer, along with the traceback,
the Python version, and the hardware/OS platform and version.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.SystemExit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Request to exit from the interpreter.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "code"
  ], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### builtins.TabError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Improper mixture of spaces and tabs.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IndentationError"
  ]
}

### builtins.True

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### builtins.TypeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Inappropriate argument type.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.UnboundLocalError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Local name referenced but not bound to a value.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.NameError"
  ]
}

### builtins.UnicodeDecodeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unicode decoding error.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "encoding", 
    "end", 
    "object", 
    "reason", 
    "start"
  ], 
  "bases": [
    "exceptions.UnicodeError"
  ]
}

### builtins.UnicodeEncodeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unicode encoding error.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "encoding", 
    "end", 
    "object", 
    "reason", 
    "start"
  ], 
  "bases": [
    "exceptions.UnicodeError"
  ]
}

### builtins.UnicodeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unicode related error.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ValueError"
  ]
}

### builtins.UnicodeTranslateError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unicode translation error.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "encoding", 
    "end", 
    "object", 
    "reason", 
    "start"
  ], 
  "bases": [
    "exceptions.UnicodeError"
  ]
}

### builtins.UnicodeWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about Unicode related problems, mostly
related to conversion problems.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### builtins.UserWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings generated by user code.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### builtins.ValueError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Inappropriate argument value (of correct type).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### builtins.Warning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warning categories.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### builtins.WindowsError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MS-Windows OS system call failed.

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "errno", 
    "filename", 
    "strerror", 
    "winerror"
  ], 
  "bases": [
    "exceptions.OSError"
  ]
}

### builtins.ZeroDivisionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Second argument to a division or modulo operation was zero.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

### builtins.abs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

abs(number) -> number

Return the absolute value of the argument.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "abs(number) -> number\n\nReturn the absolute value of the argument.", 
    "kind": "native_callable"
  }
}

### builtins.all

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

all(iterable) -> bool

Return True if bool(x) is True for all values x in the iterable.
If the iterable is empty, return True.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "all(iterable) -> bool\n\nReturn True if bool(x) is True for all values x in the iterable.\nIf the iterable is empty, return True.", 
    "kind": "native_callable"
  }
}

### builtins.any

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

any(iterable) -> bool

Return True if bool(x) is True for any x in the iterable.
If the iterable is empty, return False.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "any(iterable) -> bool\n\nReturn True if bool(x) is True for any x in the iterable.\nIf the iterable is empty, return False.", 
    "kind": "native_callable"
  }
}

### builtins.apply

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

apply(object[, args[, kwargs]]) -> value

Call a callable object with positional arguments taken from the tuple args,
and keyword arguments taken from the optional dictionary kwargs.
Note that classes are callable, as are instances with a __call__() method.

Deprecated since release 2.3. Instead, use the extended call syntax:
    function(*args, **keywords).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "apply(object[, args[, kwargs]]) -> value\n\nCall a callable object with positional arguments taken from the tuple args,\nand keyword arguments taken from the optional dictionary kwargs.\nNote that classes are callable, as are instances with a __call__() method.\n\nDeprecated since release 2.3. Instead, use the extended call syntax:\n    function(*args, **keywords).", 
    "kind": "native_callable"
  }
}

### builtins.ascii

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

### builtins.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### builtins.bin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bin(number) -> string

Return the binary representation of an integer or long integer.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bin(number) -> string\n\nReturn the binary representation of an integer or long integer.", 
    "kind": "native_callable"
  }
}

### builtins.bool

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

### builtins.buffer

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

### builtins.bytearray

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

bytearray(iterable_of_ints) -> bytearray.
bytearray(string, encoding[, errors]) -> bytearray.
bytearray(bytes_or_bytearray) -> mutable copy of bytes_or_bytearray.
bytearray(memory_view) -> bytearray.

Construct a mutable bytearray object from:
  - an iterable yielding integers in range(256)
  - a text string encoded using the specified encoding
  - a bytes or a bytearray object
  - any object implementing the buffer API.

bytearray(int) -> bytearray.

Construct a zero-initialized bytearray of the given length.

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "append", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "endswith", 
    "expandtabs", 
    "extend", 
    "find", 
    "fromhex", 
    "index", 
    "insert", 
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
    "pop", 
    "remove", 
    "replace", 
    "reverse", 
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
    "__builtin__.object"
  ]
}

### builtins.bytes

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

### builtins.bytes.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.encode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.fromhex

- Kind: method
- Signature: (cls, string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.join

- Kind: method
- Signature: (self, iterable_of_bytes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.lower

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.maketrans

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.rindex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.rstrip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.strip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.bytes.upper

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.bytes", 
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

### builtins.callable

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

callable(object) -> bool

Return whether the object is callable (i.e., some kind of function).
Note that classes are callable, as are instances with a __call__() method.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "callable(object) -> bool\n\nReturn whether the object is callable (i.e., some kind of function).\nNote that classes are callable, as are instances with a __call__() method.", 
    "kind": "native_callable"
  }
}

### builtins.chr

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

### builtins.classmethod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

classmethod(function) -> method

Convert a function to be a class method.

A class method receives the class as implicit first argument,
just like an instance method receives the instance.
To declare a class method, use this idiom:

  class C:
      @classmethod
      def f(cls, arg1, arg2, ...):
          ...

It can be called either on the class (e.g. C.f()) or on an instance
(e.g. C().f()).  The instance is ignored except for its class.
If a class method is called for a derived class, the derived class
object is passed as the implied first argument.

Class methods are different than C++ or Java static methods.
If you want those, see the staticmethod builtin.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### builtins.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### builtins.coerce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

coerce(x, y) -> (x1, y1)

Return a tuple consisting of the two numeric arguments converted to
a common type, using the same rules as used by arithmetic operations.
If coercion is not possible, raise TypeError.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "coerce(x, y) -> (x1, y1)\n\nReturn a tuple consisting of the two numeric arguments converted to\na common type, using the same rules as used by arithmetic operations.\nIf coercion is not possible, raise TypeError.", 
    "kind": "native_callable"
  }
}

### builtins.compile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

compile(source, filename, mode[, flags[, dont_inherit]]) -> code object

Compile the source string (a Python module, statement or expression)
into a code object that can be executed by the exec statement or eval().
The filename will be used for run-time error messages.
The mode must be 'exec' to compile a module, 'single' to compile a
single (interactive) statement, or 'eval' to compile an expression.
The flags argument, if present, controls which future statements influence
the compilation of the code.
The dont_inherit argument, if non-zero, stops the compilation inheriting
the effects of any future statements in effect in the code calling
compile; if absent or zero these statements do influence the compilation,
in addition to any features explicitly specified.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "compile(source, filename, mode[, flags[, dont_inherit]]) -> code object\n\nCompile the source string (a Python module, statement or expression)\ninto a code object that can be executed by the exec statement or eval().\nThe filename will be used for run-time error messages.\nThe mode must be 'exec' to compile a module, 'single' to compile a\nsingle (interactive) statement, or 'eval' to compile an expression.\nThe flags argument, if present, controls which future statements influence\nthe compilation of the code.\nThe dont_inherit argument, if non-zero, stops the compilation inheriting\nthe effects of any future statements in effect in the code calling\ncompile; if absent or zero these statements do influence the compilation,\nin addition to any features explicitly specified.", 
    "kind": "native_callable"
  }
}

### builtins.complex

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

### builtins.delattr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

delattr(object, name)

Delete a named attribute on an object; delattr(x, 'y') is equivalent to
``del x.y''.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "delattr(object, name)\n\nDelete a named attribute on an object; delattr(x, 'y') is equivalent to\n``del x.y''.", 
    "kind": "native_callable"
  }
}

### builtins.dict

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

### builtins.dir

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dir([object]) -> list of strings

If called without an argument, return the names in the current scope.
Else, return an alphabetized list of names comprising (some of) the attributes
of the given object, and of attributes reachable from it.
If the object supplies a method named __dir__, it will be used; otherwise
the default dir() logic is used and returns:
  for a module object: the module's attributes.
  for a class object:  its attributes, and recursively the attributes
    of its bases.
  for any other object: its attributes, its class's attributes, and
    recursively the attributes of its class's base classes.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "dir([object]) -> list of strings\n\nIf called without an argument, return the names in the current scope.\nElse, return an alphabetized list of names comprising (some of) the attributes\nof the given object, and of attributes reachable from it.\nIf the object supplies a method named __dir__, it will be used; otherwise\nthe default dir() logic is used and returns:\n  for a module object: the module's attributes.\n  for a class object:  its attributes, and recursively the attributes\n    of its bases.\n  for any other object: its attributes, its class's attributes, and\n    recursively the attributes of its class's base classes.", 
    "kind": "native_callable"
  }
}

### builtins.divmod

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

divmod(x, y) -> (quotient, remainder)

Return the tuple (x//y, x%y).  Invariant: div*y + mod == x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "divmod(x, y) -> (quotient, remainder)\n\nReturn the tuple (x//y, x%y).  Invariant: div*y + mod == x.", 
    "kind": "native_callable"
  }
}

### builtins.enumerate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

enumerate(iterable[, start]) -> iterator for index, value of iterable

Return an enumerate object.  iterable must be another object that supports
iteration.  The enumerate object yields pairs containing a count (from
start, which defaults to zero) and a value yielded by the iterable argument.
enumerate is useful for obtaining an indexed list:
    (0, seq[0]), (1, seq[1]), (2, seq[2]), ...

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

### builtins.eval

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

eval(source[, globals[, locals]]) -> value

Evaluate the source in the context of globals and locals.
The source may be a string representing a Python expression
or a code object as returned by compile().
The globals must be a dictionary and locals can be any mapping,
defaulting to the current globals and locals.
If only globals is given, locals defaults to it.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "eval(source[, globals[, locals]]) -> value\n\nEvaluate the source in the context of globals and locals.\nThe source may be a string representing a Python expression\nor a code object as returned by compile().\nThe globals must be a dictionary and locals can be any mapping,\ndefaulting to the current globals and locals.\nIf only globals is given, locals defaults to it.\n", 
    "kind": "native_callable"
  }
}

### builtins.execfile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

execfile(filename[, globals[, locals]])

Read and execute a Python script from a file.
The globals and locals are dictionaries, defaulting to the current
globals and locals.  If only globals is given, locals defaults to it.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "execfile(filename[, globals[, locals]])\n\nRead and execute a Python script from a file.\nThe globals and locals are dictionaries, defaulting to the current\nglobals and locals.  If only globals is given, locals defaults to it.", 
    "kind": "native_callable"
  }
}

### builtins.file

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

### builtins.filter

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

### builtins.float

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

### builtins.format

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

format(value[, format_spec]) -> string

Returns value.__format__(format_spec)
format_spec defaults to the empty string.
See the Format Specification Mini-Language section of help('FORMATTING') for
details.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "format(value[, format_spec]) -> string\n\nReturns value.__format__(format_spec)\nformat_spec defaults to the empty string.\nSee the Format Specification Mini-Language section of help('FORMATTING') for\ndetails.", 
    "kind": "native_callable"
  }
}

### builtins.frozenset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

frozenset() -> empty frozenset object
frozenset(iterable) -> frozenset object

Build an immutable unordered collection of unique elements.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "copy", 
    "difference", 
    "intersection", 
    "isdisjoint", 
    "issubset", 
    "issuperset", 
    "symmetric_difference", 
    "union"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### builtins.getattr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getattr(object, name[, default]) -> value

Get a named attribute from an object; getattr(x, 'y') is equivalent to x.y.
When a default argument is given, it is returned when the attribute doesn't
exist; without it, an exception is raised in that case.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getattr(object, name[, default]) -> value\n\nGet a named attribute from an object; getattr(x, 'y') is equivalent to x.y.\nWhen a default argument is given, it is returned when the attribute doesn't\nexist; without it, an exception is raised in that case.", 
    "kind": "native_callable"
  }
}

### builtins.globals

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

globals() -> dictionary

Return the dictionary containing the current scope's global variables.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "globals() -> dictionary\n\nReturn the dictionary containing the current scope's global variables.", 
    "kind": "native_callable"
  }
}

### builtins.hasattr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

hasattr(object, name) -> bool

Return whether the object has an attribute with the given name.
(This is done by calling getattr(object, name) and catching exceptions.)

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "hasattr(object, name) -> bool\n\nReturn whether the object has an attribute with the given name.\n(This is done by calling getattr(object, name) and catching exceptions.)", 
    "kind": "native_callable"
  }
}

### builtins.hash

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

hash(object) -> integer

Return a hash value for the object.  Two objects with the same value have
the same hash value.  The reverse is not necessarily true, but likely.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "hash(object) -> integer\n\nReturn a hash value for the object.  Two objects with the same value have\nthe same hash value.  The reverse is not necessarily true, but likely.", 
    "kind": "native_callable"
  }
}

### builtins.help

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "bw_site._Helper"
}

### builtins.hex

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

### builtins.id

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

id(object) -> integer

Return the identity of an object.  This is guaranteed to be unique among
simultaneously existing objects.  (Hint: it's the object's memory address.)

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "id(object) -> integer\n\nReturn the identity of an object.  This is guaranteed to be unique among\nsimultaneously existing objects.  (Hint: it's the object's memory address.)", 
    "kind": "native_callable"
  }
}

### builtins.input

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

### builtins.int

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

### builtins.int.from_bytes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.int", 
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

### builtins.int.to_bytes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.int", 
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

### builtins.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

### builtins.isinstance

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

### builtins.issubclass

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

issubclass(C, B) -> bool

Return whether class C is a subclass (i.e., a derived class) of class B.
When using a tuple as the second argument issubclass(X, (A, B, ...)),
is a shortcut for issubclass(X, A) or issubclass(X, B) or ... (etc.).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "issubclass(C, B) -> bool\n\nReturn whether class C is a subclass (i.e., a derived class) of class B.\nWhen using a tuple as the second argument issubclass(X, (A, B, ...)),\nis a shortcut for issubclass(X, A) or issubclass(X, B) or ... (etc.).", 
    "kind": "native_callable"
  }
}

### builtins.iter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

iter(collection) -> iterator
iter(callable, sentinel) -> iterator

Get an iterator from an object.  In the first form, the argument must
supply its own iterator, or be a sequence.
In the second form, the callable is called until it returns the sentinel.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "iter(collection) -> iterator\niter(callable, sentinel) -> iterator\n\nGet an iterator from an object.  In the first form, the argument must\nsupply its own iterator, or be a sequence.\nIn the second form, the callable is called until it returns the sentinel.", 
    "kind": "native_callable"
  }
}

### builtins.len

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

len(object) -> integer

Return the number of items of a sequence or collection.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "len(object) -> integer\n\nReturn the number of items of a sequence or collection.", 
    "kind": "native_callable"
  }
}

### builtins.list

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

### builtins.list.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.list", 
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

### builtins.list.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.list", 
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

### builtins.locals

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

locals() -> dictionary

Update and return a dictionary containing the current scope's local variables.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "locals() -> dictionary\n\nUpdate and return a dictionary containing the current scope's local variables.", 
    "kind": "native_callable"
  }
}

### builtins.long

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

### builtins.map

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

### builtins.max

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

### builtins.memoryview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

memoryview(object)

Create a new memoryview object which references the given object.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "format", 
    "itemsize", 
    "ndim", 
    "readonly", 
    "shape", 
    "strides", 
    "suboffsets", 
    "tobytes", 
    "tolist"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### builtins.min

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

### builtins.next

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

### builtins.object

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

### builtins.object.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.object", 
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

### builtins.oct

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

### builtins.open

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

### builtins.ord

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ord(c) -> integer

Return the integer ordinal of a one-character string.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ord(c) -> integer\n\nReturn the integer ordinal of a one-character string.", 
    "kind": "native_callable"
  }
}

### builtins.pow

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

### builtins.print

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

print(value, ..., sep=' ', end='\n', file=sys.stdout)

Prints the values to a stream, or to sys.stdout by default.
Optional keyword arguments:
file: a file-like object (stream); defaults to the current sys.stdout.
sep:  string inserted between values, default a space.
end:  string appended after the last value, default a newline.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "print(value, ..., sep=' ', end='\\n', file=sys.stdout)\n\nPrints the values to a stream, or to sys.stdout by default.\nOptional keyword arguments:\nfile: a file-like object (stream); defaults to the current sys.stdout.\nsep:  string inserted between values, default a space.\nend:  string appended after the last value, default a newline.", 
    "kind": "native_callable"
  }
}

### builtins.property

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

property(fget=None, fset=None, fdel=None, doc=None) -> property attribute

fget is a function to be used for getting an attribute value, and likewise
fset is a function for setting, and fdel a function for del'ing, an
attribute.  Typical use is to define a managed attribute x:

class C(object):
    def getx(self): return self._x
    def setx(self, value): self._x = value
    def delx(self): del self._x
    x = property(getx, setx, delx, "I'm the 'x' property.")

Decorators make defining new properties or modifying existing ones easy:

class C(object):
    @property
    def x(self):
        "I am the 'x' property."
        return self._x
    @x.setter
    def x(self, value):
        self._x = value
    @x.deleter
    def x(self):
        del self._x


Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "deleter", 
    "fdel", 
    "fget", 
    "fset", 
    "getter", 
    "setter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### builtins.range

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

### builtins.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.range", 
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

### builtins.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.range", 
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

### builtins.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.range", 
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

### builtins.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "builtins.range"
}

### builtins.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "builtins.range"
}

### builtins.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "builtins.range"
}

### builtins.raw_input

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

### builtins.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "reduce(function, sequence[, initial]) -> value\n\nApply a function of two arguments cumulatively to the items of a sequence,\nfrom left to right, so as to reduce the sequence to a single value.\nFor example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates\n((((1+2)+3)+4)+5).  If initial is present, it is placed before the items\nof the sequence in the calculation, and serves as a default when the\nsequence is empty.", 
    "kind": "native_callable"
  }
}

### builtins.reload

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reload(module) -> module

Reload the module.  The module must have been successfully imported before.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "reload(module) -> module\n\nReload the module.  The module must have been successfully imported before.", 
    "kind": "native_callable"
  }
}

### builtins.repr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

repr(object) -> string

Return the canonical string representation of the object.
For most object types, eval(repr(object)) == object.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "repr(object) -> string\n\nReturn the canonical string representation of the object.\nFor most object types, eval(repr(object)) == object.", 
    "kind": "native_callable"
  }
}

### builtins.reversed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

reversed(sequence) -> reverse iterator over values of the sequence

Return a reverse iterator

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

### builtins.round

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

### builtins.set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

set() -> new empty set object
set(iterable) -> new set object

Build an unordered collection of unique elements.

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "add", 
    "clear", 
    "copy", 
    "difference", 
    "difference_update", 
    "discard", 
    "intersection", 
    "intersection_update", 
    "isdisjoint", 
    "issubset", 
    "issuperset", 
    "pop", 
    "remove", 
    "symmetric_difference", 
    "symmetric_difference_update", 
    "union", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### builtins.setattr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setattr(object, name, value)

Set a named attribute on an object; setattr(x, 'y', v) is equivalent to
``x.y = v''.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setattr(object, name, value)\n\nSet a named attribute on an object; setattr(x, 'y', v) is equivalent to\n``x.y = v''.", 
    "kind": "native_callable"
  }
}

### builtins.slice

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

### builtins.sorted

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sorted(iterable, cmp=None, key=None, reverse=False) --> new sorted list

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sorted(iterable, cmp=None, key=None, reverse=False) --> new sorted list", 
    "kind": "native_callable"
  }
}

### builtins.staticmethod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

staticmethod(function) -> method

Convert a function to be a static method.

A static method does not receive an implicit first argument.
To declare a static method, use this idiom:

     class C:
         @staticmethod
         def f(arg1, arg2, ...):
             ...

It can be called either on the class (e.g. C.f()) or on an instance
(e.g. C().f()).  The instance is ignored except for its class.

Static methods in Python are similar to those found in Java or C++.
For a more advanced concept, see the classmethod builtin.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### builtins.str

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

### builtins.str.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.str.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "builtins.str", 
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

### builtins.sum

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sum(iterable[, start]) -> value

Return the sum of an iterable or sequence of numbers (NOT strings)
plus the value of 'start' (which defaults to 0).  When the sequence is
empty, return start.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sum(iterable[, start]) -> value\n\nReturn the sum of an iterable or sequence of numbers (NOT strings)\nplus the value of 'start' (which defaults to 0).  When the sequence is\nempty, return start.", 
    "kind": "native_callable"
  }
}

### builtins.super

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

### builtins.tuple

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

### builtins.type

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

### builtins.unichr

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

### builtins.unicode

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

### builtins.vars

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

vars([object]) -> dictionary

Without arguments, equivalent to locals().
With an argument, equivalent to object.__dict__.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "vars([object]) -> dictionary\n\nWithout arguments, equivalent to locals().\nWith an argument, equivalent to object.__dict__.", 
    "kind": "native_callable"
  }
}

### builtins.xrange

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

### builtins.zip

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

- builtins.ArithmeticError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.AssertionError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.AttributeError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.BaseException — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.BufferError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.BytesWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- builtins.DeprecationWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- builtins.EOFError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.EnvironmentError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.Exception — INHERITS → exceptions.BaseException (Runtime class __bases__)
- builtins.FloatingPointError — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)
- builtins.FutureWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- builtins.GeneratorExit — INHERITS → exceptions.BaseException (Runtime class __bases__)
- builtins.IOError — INHERITS → exceptions.EnvironmentError (Runtime class __bases__)
- builtins.ImportError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.ImportWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- builtins.IndentationError — INHERITS → exceptions.SyntaxError (Runtime class __bases__)
- builtins.IndexError — INHERITS → exceptions.LookupError (Runtime class __bases__)
- builtins.KeyError — INHERITS → exceptions.LookupError (Runtime class __bases__)
- builtins.KeyboardInterrupt — INHERITS → exceptions.BaseException (Runtime class __bases__)
- builtins.LookupError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.MemoryError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.NameError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.NotImplementedError — INHERITS → exceptions.RuntimeError (Runtime class __bases__)
- builtins.OSError — INHERITS → exceptions.EnvironmentError (Runtime class __bases__)
- builtins.OverflowError — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)
- builtins.PendingDeprecationWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- builtins.ReferenceError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.RuntimeError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.RuntimeWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- builtins.StandardError — INHERITS → exceptions.Exception (Runtime class __bases__)
- builtins.StopIteration — INHERITS → exceptions.Exception (Runtime class __bases__)
- builtins.SyntaxError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.SyntaxWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- builtins.SystemError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.SystemExit — INHERITS → exceptions.BaseException (Runtime class __bases__)
- builtins.TabError — INHERITS → exceptions.IndentationError (Runtime class __bases__)
- builtins.TypeError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.UnboundLocalError — INHERITS → exceptions.NameError (Runtime class __bases__)
- builtins.UnicodeDecodeError — INHERITS → exceptions.UnicodeError (Runtime class __bases__)
- builtins.UnicodeEncodeError — INHERITS → exceptions.UnicodeError (Runtime class __bases__)
- builtins.UnicodeError — INHERITS → exceptions.ValueError (Runtime class __bases__)
- builtins.UnicodeTranslateError — INHERITS → exceptions.UnicodeError (Runtime class __bases__)
- builtins.UnicodeWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- builtins.UserWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- builtins.ValueError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- builtins.Warning — INHERITS → exceptions.Exception (Runtime class __bases__)
- builtins.WindowsError — INHERITS → exceptions.OSError (Runtime class __bases__)
- builtins.ZeroDivisionError — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)
- builtins.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.bool — INHERITS → __builtin__.int (Runtime class __bases__)
- builtins.buffer — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.bytearray — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.decode (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.encode (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.endswith (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.find (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.fromhex (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.index (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.join (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.lower (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.maketrans (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.partition (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.replace (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.rfind (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.rindex (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.rpartition (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.rsplit (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.rstrip (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.split (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.splitlines (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.startswith (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.strip (Runtime class dictionary)
- builtins.bytes — DECLARES_METHOD → builtins.bytes.upper (Runtime class dictionary)
- builtins.bytes — INHERITS → __builtin__.str (Runtime class __bases__)
- builtins.classmethod — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.complex — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- builtins.enumerate — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.file — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.filter — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.float — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.frozenset — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.int — DECLARES_METHOD → builtins.int.from_bytes (Runtime class dictionary)
- builtins.int — DECLARES_METHOD → builtins.int.to_bytes (Runtime class dictionary)
- builtins.int — INHERITS → __builtin__.long (Runtime class __bases__)
- builtins.list — DECLARES_METHOD → builtins.list.clear (Runtime class dictionary)
- builtins.list — DECLARES_METHOD → builtins.list.copy (Runtime class dictionary)
- builtins.list — INHERITS → __builtin__.list (Runtime class __bases__)
- builtins.long — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.map — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.memoryview — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.object — DECLARES_METHOD → builtins.object.next (Runtime class dictionary)
- builtins.object — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.property — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.range — DECLARES_METHOD → builtins.range._newrange__getitem_slice (Runtime class dictionary)
- builtins.range — DECLARES_METHOD → builtins.range.count (Runtime class dictionary)
- builtins.range — DECLARES_METHOD → builtins.range.index (Runtime class dictionary)
- builtins.range — DECLARES_PROPERTY → builtins.range.start (Runtime property descriptor)
- builtins.range — DECLARES_PROPERTY → builtins.range.step (Runtime property descriptor)
- builtins.range — DECLARES_PROPERTY → builtins.range.stop (Runtime property descriptor)
- builtins.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- builtins.reversed — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.set — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.slice — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.staticmethod — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.str — DECLARES_METHOD → builtins.str.decode (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.encode (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.endswith (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.find (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.format_map (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.index (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.isidentifier (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.isprintable (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.join (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.maketrans (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.partition (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.replace (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.rfind (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.rpartition (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.rsplit (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.split (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.splitlines (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.startswith (Runtime class dictionary)
- builtins.str — DECLARES_METHOD → builtins.str.translate (Runtime class dictionary)
- builtins.str — INHERITS → __builtin__.unicode (Runtime class __bases__)
- builtins.tuple — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.type — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- builtins.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- builtins — EXPOSES_RUNTIME_INSTANCE → bw_site._Helper (Instance found in module global namespace)
- builtins — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:12Z | runtime_introspection | Read-only REPL inventory: 185 symbols and 133 relationships.
