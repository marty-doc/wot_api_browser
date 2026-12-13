# exceptions runtime API

- Module: exceptions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:19Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### exceptions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Python's standard exception class hierarchy.

Exceptions found here are defined both in the exceptions module and the
built-in namespace.  It is recommended that user-defined exceptions
inherit from Exception.  See the documentation for the exception
inheritance hierarchy.


Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ArithmeticError", 
    "AssertionError", 
    "AttributeError", 
    "BaseException", 
    "BufferError", 
    "BytesWarning", 
    "DeprecationWarning", 
    "EOFError", 
    "EnvironmentError", 
    "Exception", 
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
    "ZeroDivisionError"
  ]
}

### exceptions.ArithmeticError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for arithmetic errors.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.AssertionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Assertion failed.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.AttributeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attribute not found.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.BaseException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Common base class for all exceptions

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "args", 
    "message"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### exceptions.BufferError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Buffer error.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.BytesWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about bytes and bytearray related problems, 
mostly related to comparing to str.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### exceptions.DeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about deprecated features.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### exceptions.EOFError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Read beyond end of file.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.EnvironmentError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for I/O related errors.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "errno", 
    "filename", 
    "strerror"
  ], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.Exception

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Common base class for all non-exit exceptions.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### exceptions.FloatingPointError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Floating point operation failed.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

### exceptions.FutureWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about constructs that will change semantically
in the future.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### exceptions.GeneratorExit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Request that a generator exit.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### exceptions.IOError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

I/O operation failed.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.EnvironmentError"
  ]
}

### exceptions.ImportError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Import can't find module, or can't find name in module.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.ImportWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about probable mistakes in module imports

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### exceptions.IndentationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Improper indentation.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.SyntaxError"
  ]
}

### exceptions.IndexError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Sequence index out of range.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.LookupError"
  ]
}

### exceptions.KeyError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Mapping key not found.

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "exceptions.LookupError"
  ]
}

### exceptions.KeyboardInterrupt

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Program interrupted by user.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### exceptions.LookupError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for lookup errors.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.MemoryError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Out of memory.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.NameError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Name not found globally.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.NotImplementedError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Method or function hasn't been implemented yet.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.RuntimeError"
  ]
}

### exceptions.OSError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OS system call failed.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.EnvironmentError"
  ]
}

### exceptions.OverflowError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Result too large to be represented.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

### exceptions.PendingDeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about features which will be deprecated
in the future.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### exceptions.ReferenceError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Weak ref proxy used after referent went away.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.RuntimeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unspecified run-time error.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.RuntimeWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about dubious runtime behavior.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### exceptions.StandardError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for all standard Python exceptions that do not represent
interpreter exiting.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### exceptions.StopIteration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Signal the end from iterator.next().

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### exceptions.SyntaxError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Invalid syntax.

Attributes JSON:
{
  "attribute_count": 10, 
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

### exceptions.SyntaxWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about dubious syntax.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### exceptions.SystemError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Internal error in the Python interpreter.

Please report this to the Python maintainer, along with the traceback,
the Python version, and the hardware/OS platform and version.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.SystemExit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Request to exit from the interpreter.

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "code"
  ], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### exceptions.TabError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Improper mixture of spaces and tabs.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IndentationError"
  ]
}

### exceptions.TypeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Inappropriate argument type.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.UnboundLocalError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Local name referenced but not bound to a value.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.NameError"
  ]
}

### exceptions.UnicodeDecodeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unicode decoding error.

Attributes JSON:
{
  "attribute_count": 9, 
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

### exceptions.UnicodeEncodeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unicode encoding error.

Attributes JSON:
{
  "attribute_count": 9, 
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

### exceptions.UnicodeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unicode related error.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ValueError"
  ]
}

### exceptions.UnicodeTranslateError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Unicode translation error.

Attributes JSON:
{
  "attribute_count": 9, 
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

### exceptions.UnicodeWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings about Unicode related problems, mostly
related to conversion problems.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### exceptions.UserWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warnings generated by user code.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

### exceptions.ValueError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Inappropriate argument value (of correct type).

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### exceptions.Warning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Base class for warning categories.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### exceptions.WindowsError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MS-Windows OS system call failed.

Attributes JSON:
{
  "attribute_count": 8, 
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

### exceptions.ZeroDivisionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Second argument to a division or modulo operation was zero.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- exceptions.ArithmeticError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.AssertionError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.AttributeError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.BaseException — INHERITS → __builtin__.object (Runtime class __bases__)
- exceptions.BufferError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.BytesWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- exceptions.DeprecationWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- exceptions.EOFError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.EnvironmentError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.Exception — INHERITS → exceptions.BaseException (Runtime class __bases__)
- exceptions.FloatingPointError — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)
- exceptions.FutureWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- exceptions.GeneratorExit — INHERITS → exceptions.BaseException (Runtime class __bases__)
- exceptions.IOError — INHERITS → exceptions.EnvironmentError (Runtime class __bases__)
- exceptions.ImportError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.ImportWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- exceptions.IndentationError — INHERITS → exceptions.SyntaxError (Runtime class __bases__)
- exceptions.IndexError — INHERITS → exceptions.LookupError (Runtime class __bases__)
- exceptions.KeyError — INHERITS → exceptions.LookupError (Runtime class __bases__)
- exceptions.KeyboardInterrupt — INHERITS → exceptions.BaseException (Runtime class __bases__)
- exceptions.LookupError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.MemoryError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.NameError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.NotImplementedError — INHERITS → exceptions.RuntimeError (Runtime class __bases__)
- exceptions.OSError — INHERITS → exceptions.EnvironmentError (Runtime class __bases__)
- exceptions.OverflowError — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)
- exceptions.PendingDeprecationWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- exceptions.ReferenceError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.RuntimeError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.RuntimeWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- exceptions.StandardError — INHERITS → exceptions.Exception (Runtime class __bases__)
- exceptions.StopIteration — INHERITS → exceptions.Exception (Runtime class __bases__)
- exceptions.SyntaxError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.SyntaxWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- exceptions.SystemError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.SystemExit — INHERITS → exceptions.BaseException (Runtime class __bases__)
- exceptions.TabError — INHERITS → exceptions.IndentationError (Runtime class __bases__)
- exceptions.TypeError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.UnboundLocalError — INHERITS → exceptions.NameError (Runtime class __bases__)
- exceptions.UnicodeDecodeError — INHERITS → exceptions.UnicodeError (Runtime class __bases__)
- exceptions.UnicodeEncodeError — INHERITS → exceptions.UnicodeError (Runtime class __bases__)
- exceptions.UnicodeError — INHERITS → exceptions.ValueError (Runtime class __bases__)
- exceptions.UnicodeTranslateError — INHERITS → exceptions.UnicodeError (Runtime class __bases__)
- exceptions.UnicodeWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- exceptions.UserWarning — INHERITS → exceptions.Warning (Runtime class __bases__)
- exceptions.ValueError — INHERITS → exceptions.StandardError (Runtime class __bases__)
- exceptions.Warning — INHERITS → exceptions.Exception (Runtime class __bases__)
- exceptions.WindowsError — INHERITS → exceptions.OSError (Runtime class __bases__)
- exceptions.ZeroDivisionError — INHERITS → exceptions.ArithmeticError (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:48Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 49 relationships.
