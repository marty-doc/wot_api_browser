# __builtin__ runtime API

- Module: __builtin__
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:11Z
- Symbols: 133
- Resources: 0

## Runtime symbols

### __builtin__

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Built-in functions, exceptions, and other objects.

Noteworthy: None is the `nil' object; Ellipsis represents `...' in slices.

Attributes JSON:
{
  "attribute_count": 134, 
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
    "all", 
    "any", 
    "apply", 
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
    "tuple", 
    "type", 
    "unichr", 
    "unicode", 
    "vars", 
    "xrange", 
    "zip"
  ]
}

### __builtin__.ArithmeticError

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

### __builtin__.AssertionError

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

### __builtin__.AttributeError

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

### __builtin__.BaseException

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

### __builtin__.BufferError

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

### __builtin__.BytesWarning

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

### __builtin__.DeprecationWarning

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

### __builtin__.EOFError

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

### __builtin__.EnvironmentError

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

### __builtin__.Exception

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

### __builtin__.False

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### __builtin__.FloatingPointError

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

### __builtin__.FutureWarning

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

### __builtin__.GeneratorExit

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

### __builtin__.IOError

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

### __builtin__.ImportError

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

### __builtin__.ImportWarning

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

### __builtin__.IndentationError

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

### __builtin__.IndexError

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

### __builtin__.KeyError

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

### __builtin__.KeyboardInterrupt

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

### __builtin__.LookupError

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

### __builtin__.MemoryError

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

### __builtin__.NameError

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

### __builtin__.None

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### __builtin__.NotImplementedError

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

### __builtin__.OSError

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

### __builtin__.OverflowError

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

### __builtin__.PendingDeprecationWarning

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

### __builtin__.ReferenceError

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

### __builtin__.RuntimeError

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

### __builtin__.RuntimeWarning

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

### __builtin__.StandardError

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

### __builtin__.StopIteration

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

### __builtin__.SyntaxError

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

### __builtin__.SyntaxWarning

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

### __builtin__.SystemError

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

### __builtin__.SystemExit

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

### __builtin__.TabError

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

### __builtin__.True

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### __builtin__.TypeError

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

### __builtin__.UnboundLocalError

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

### __builtin__.UnicodeDecodeError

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

### __builtin__.UnicodeEncodeError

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

### __builtin__.UnicodeError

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

### __builtin__.UnicodeTranslateError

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

### __builtin__.UnicodeWarning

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

### __builtin__.UserWarning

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

### __builtin__.ValueError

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

### __builtin__.Warning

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

### __builtin__.WindowsError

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

### __builtin__.ZeroDivisionError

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

### __builtin__.abs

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

### __builtin__.all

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

### __builtin__.any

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

### __builtin__.apply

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

### __builtin__.basestring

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

### __builtin__.bin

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

### __builtin__.bool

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

### __builtin__.buffer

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

### __builtin__.bytearray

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

### __builtin__.bytes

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

### __builtin__.callable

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

### __builtin__.chr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

chr(i) -> character

Return a string of one character with ordinal i; 0 <= i < 256.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "chr(i) -> character\n\nReturn a string of one character with ordinal i; 0 <= i < 256.", 
    "kind": "native_callable"
  }
}

### __builtin__.classmethod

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

### __builtin__.cmp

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

### __builtin__.coerce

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

### __builtin__.compile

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

### __builtin__.complex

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

### __builtin__.delattr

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

### __builtin__.dict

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

### __builtin__.dir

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

### __builtin__.divmod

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

### __builtin__.enumerate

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

### __builtin__.eval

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

### __builtin__.execfile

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

### __builtin__.file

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

### __builtin__.filter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### __builtin__.float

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

### __builtin__.format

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

### __builtin__.frozenset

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

### __builtin__.getattr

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

### __builtin__.globals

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

### __builtin__.hasattr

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

### __builtin__.hash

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

### __builtin__.help

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "bw_site._Helper"
}

### __builtin__.hex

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

### __builtin__.id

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

### __builtin__.input

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

input([prompt]) -> value

Equivalent to eval(raw_input(prompt)).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "input([prompt]) -> value\n\nEquivalent to eval(raw_input(prompt)).", 
    "kind": "native_callable"
  }
}

### __builtin__.int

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

### __builtin__.intern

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

### __builtin__.isinstance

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

### __builtin__.issubclass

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

### __builtin__.iter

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

### __builtin__.len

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

### __builtin__.list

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

### __builtin__.locals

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

### __builtin__.long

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

### __builtin__.map

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### __builtin__.max

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

max(iterable[, key=func]) -> value
max(a, b, c, ...[, key=func]) -> value

With a single iterable argument, return its largest item.
With two or more arguments, return the largest argument.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "max(iterable[, key=func]) -> value\nmax(a, b, c, ...[, key=func]) -> value\n\nWith a single iterable argument, return its largest item.\nWith two or more arguments, return the largest argument.", 
    "kind": "native_callable"
  }
}

### __builtin__.memoryview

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

### __builtin__.min

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

min(iterable[, key=func]) -> value
min(a, b, c, ...[, key=func]) -> value

With a single iterable argument, return its smallest item.
With two or more arguments, return the smallest argument.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "min(iterable[, key=func]) -> value\nmin(a, b, c, ...[, key=func]) -> value\n\nWith a single iterable argument, return its smallest item.\nWith two or more arguments, return the smallest argument.", 
    "kind": "native_callable"
  }
}

### __builtin__.next

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

next(iterator[, default])

Return the next item from the iterator. If default is given and the iterator
is exhausted, it is returned instead of raising StopIteration.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "next(iterator[, default])\n\nReturn the next item from the iterator. If default is given and the iterator\nis exhausted, it is returned instead of raising StopIteration.", 
    "kind": "native_callable"
  }
}

### __builtin__.object

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

The most base type

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### __builtin__.oct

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

### __builtin__.open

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

### __builtin__.ord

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

### __builtin__.pow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pow(x, y[, z]) -> number

With two arguments, equivalent to x**y.  With three arguments,
equivalent to (x**y) % z, but may be more efficient (e.g. for longs).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "pow(x, y[, z]) -> number\n\nWith two arguments, equivalent to x**y.  With three arguments,\nequivalent to (x**y) % z, but may be more efficient (e.g. for longs).", 
    "kind": "native_callable"
  }
}

### __builtin__.print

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

### __builtin__.property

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

### __builtin__.range

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### __builtin__.raw_input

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

### __builtin__.reduce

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

### __builtin__.reload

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

### __builtin__.repr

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

### __builtin__.reversed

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

### __builtin__.round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

round(number[, ndigits]) -> floating point number

Round a number to a given precision in decimal digits (default 0 digits).
This always returns a floating point number.  Precision may be negative.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "round(number[, ndigits]) -> floating point number\n\nRound a number to a given precision in decimal digits (default 0 digits).\nThis always returns a floating point number.  Precision may be negative.", 
    "kind": "native_callable"
  }
}

### __builtin__.set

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

### __builtin__.setattr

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

### __builtin__.slice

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

### __builtin__.sorted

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

### __builtin__.staticmethod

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

### __builtin__.str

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

### __builtin__.sum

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

### __builtin__.super

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

super(type, obj) -> bound super object; requires isinstance(obj, type)
super(type) -> unbound super object
super(type, type2) -> bound super object; requires issubclass(type2, type)
Typical use to call a cooperative superclass method:
class C(B):
    def meth(self, arg):
        super(C, self).meth(arg)

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### __builtin__.tuple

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

### __builtin__.type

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

### __builtin__.unichr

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

### __builtin__.unicode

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

### __builtin__.vars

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

### __builtin__.xrange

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

### __builtin__.zip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]\n\nReturn a list of tuples, where each tuple contains the i-th element\nfrom each of the argument sequences.  The returned list is truncated\nin length to the length of the shortest argument sequence.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- __builtin__.ArithmeticError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.AssertionError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.AttributeError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.BaseException — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.BufferError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.BytesWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- __builtin__.DeprecationWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- __builtin__.EOFError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.EnvironmentError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.Exception — INHERITS → exceptions.BaseException (Runtime class __bases__)
- __builtin__.FloatingPointError — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)
- __builtin__.FutureWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- __builtin__.GeneratorExit — INHERITS → exceptions.BaseException (Runtime class __bases__)
- __builtin__.IOError — INHERITS → exceptions.EnvironmentError (Runtime class __bases__)
- __builtin__.ImportError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.ImportWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- __builtin__.IndentationError — INHERITS → exceptions.SyntaxError (Runtime class __bases__)
- __builtin__.IndexError — INHERITS → exceptions.LookupError (Runtime class __bases__)
- __builtin__.KeyError — INHERITS → exceptions.LookupError (Runtime class __bases__)
- __builtin__.KeyboardInterrupt — INHERITS → exceptions.BaseException (Runtime class __bases__)
- __builtin__.LookupError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.MemoryError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.NameError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.NotImplementedError — INHERITS → exceptions.RuntimeError (Runtime class __bases__)
- __builtin__.OSError — INHERITS → exceptions.EnvironmentError (Runtime class __bases__)
- __builtin__.OverflowError — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)
- __builtin__.PendingDeprecationWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- __builtin__.ReferenceError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.RuntimeError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.RuntimeWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- __builtin__.StandardError — INHERITS → exceptions.Exception (Runtime class __bases__)
- __builtin__.StopIteration — INHERITS → exceptions.Exception (Runtime class __bases__)
- __builtin__.SyntaxError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.SyntaxWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- __builtin__.SystemError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.SystemExit — INHERITS → exceptions.BaseException (Runtime class __bases__)
- __builtin__.TabError — INHERITS → exceptions.IndentationError (Runtime class __bases__)
- __builtin__.TypeError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.UnboundLocalError — INHERITS → exceptions.NameError (Runtime class __bases__)
- __builtin__.UnicodeDecodeError — INHERITS → exceptions.UnicodeError (Runtime class __bases__)
- __builtin__.UnicodeEncodeError — INHERITS → exceptions.UnicodeError (Runtime class __bases__)
- __builtin__.UnicodeError — INHERITS → exceptions.ValueError (Runtime class __bases__)
- __builtin__.UnicodeTranslateError — INHERITS → exceptions.UnicodeError (Runtime class __bases__)
- __builtin__.UnicodeWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- __builtin__.UserWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- __builtin__.ValueError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- __builtin__.Warning — INHERITS → exceptions.Exception (Runtime class __bases__)
- __builtin__.WindowsError — INHERITS → exceptions.OSError (Runtime class __bases__)
- __builtin__.ZeroDivisionError — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)
- __builtin__.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.bool — INHERITS → __builtin__.int (Runtime class __bases__)
- __builtin__.buffer — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.bytearray — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.bytes — INHERITS → __builtin__.basestring (Runtime class __bases__)
- __builtin__.classmethod — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.complex — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.dict — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.enumerate — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.file — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.float — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.frozenset — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.int — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.list — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.long — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.memoryview — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.property — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.reversed — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.set — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.slice — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.staticmethod — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.str — INHERITS → __builtin__.basestring (Runtime class __bases__)
- __builtin__.super — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.tuple — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.type — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- __builtin__.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- __builtin__ — EXPOSES_RUNTIME_INSTANCE → bw_site._Helper (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:11Z | runtime_introspection | Read-only REPL inventory: 133 symbols and 77 relationships.
