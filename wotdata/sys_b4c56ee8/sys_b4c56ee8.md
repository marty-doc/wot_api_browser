# sys runtime API

- Module: sys
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:13Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### sys

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

This module provides access to some objects used or maintained by the
interpreter and to functions that interact strongly with the interpreter.

Dynamic objects:

argv -- command line arguments; argv[0] is the script pathname if known
path -- module search path; path[0] is the script directory, else ''
modules -- dictionary of loaded modules

displayhook -- called to show results in an interactive session
excepthook -- called to handle any uncaught exception other than SystemExit
  To customize printing in an interactive session or to install a custom
  top-level exception handler, assign other functions to replace these.

exitfunc -- if sys.exitfunc exists, this routine is called when Python exits
  Assigning to sys.exitfunc is deprecated; use the atexit module instead.

stdin -- standard input file object; used by raw_input() and input()
stdout -- standard output file object; used by the print statement
stderr -- standard error object; used for error messages
  By assigning other file objects (or objects that behave like files)
  to these, it is possible to redirect all of the interpreter's I/O.

last_type -- type of last uncaught exception
last_value -- value of last uncaught exception
last_traceback -- traceback of last uncaught exception
  These three are only available in an interactive session after a
  traceback has been printed.

exc_type -- type of exception currently being handled
exc_value -- value of exception currently being handled
exc_traceback -- traceback of exception currently being handled
  The function exc_info() should be used instead of these three,
  because it is thread-safe.

Static objects:

float_info -- a dict with information about the float inplementation.
long_info -- a struct sequence with information about the long implementation.
maxint -- the largest supported integer (the smallest is -maxint-1)
maxsize -- the largest supported length of containers.
maxunicode -- the largest supported character
builtin_module_names -- tuple of mo

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "_clear_type_cache", 
    "_current_frames", 
    "_getframe", 
    "_git", 
    "api_version", 
    "argv", 
    "builtin_module_names", 
    "byteorder", 
    "call_tracing", 
    "callstats", 
    "copyright", 
    "displayhook", 
    "dllhandle", 
    "dont_write_bytecode", 
    "exc_clear", 
    "exc_info", 
    "exc_traceback", 
    "exc_type", 
    "exc_value", 
    "excepthook", 
    "exec_prefix", 
    "executable", 
    "exit", 
    "exitfunc", 
    "flags", 
    "float_info", 
    "float_repr_style", 
    "getcheckinterval", 
    "getdefaultencoding", 
    "getfilesystemencoding", 
    "getprofile", 
    "getrecursionlimit", 
    "getrefcount", 
    "getsizeof", 
    "gettrace", 
    "getwindowsversion", 
    "hexversion", 
    "long_info", 
    "maxint", 
    "maxsize", 
    "maxunicode", 
    "meta_path", 
    "modules", 
    "path", 
    "path_hooks", 
    "path_importer_cache", 
    "platform", 
    "prefix", 
    "py2_modules", 
    "py3kwarning", 
    "setcheckinterval", 
    "setprofile", 
    "setrecursionlimit", 
    "settrace", 
    "stderr", 
    "stdin", 
    "stdout", 
    "subversion", 
    "version", 
    "version_info", 
    "warnoptions", 
    "winver"
  ]
}

### sys._clear_type_cache

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

_clear_type_cache() -> None
Clear the internal type lookup cache.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "_clear_type_cache() -> None\nClear the internal type lookup cache.", 
    "kind": "native_callable"
  }
}

### sys._current_frames

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

_current_frames() -> dictionary

Return a dictionary mapping each current thread T's thread id to T's
current stack frame.

This function should be used for specialized purposes only.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "_current_frames() -> dictionary\n\nReturn a dictionary mapping each current thread T's thread id to T's\ncurrent stack frame.\n\nThis function should be used for specialized purposes only.", 
    "kind": "native_callable"
  }
}

### sys._getframe

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

_getframe([depth]) -> frameobject

Return a frame object from the call stack.  If optional integer depth is
given, return the frame object that many calls below the top of the stack.
If that is deeper than the call stack, ValueError is raised.  The default
for depth is zero, returning the frame at the top of the call stack.

This function should be used for internal and specialized
purposes only.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "_getframe([depth]) -> frameobject\n\nReturn a frame object from the call stack.  If optional integer depth is\ngiven, return the frame object that many calls below the top of the stack.\nIf that is deeper than the call stack, ValueError is raised.  The default\nfor depth is zero, returning the frame at the top of the call stack.\n\nThis function should be used for internal and specialized\npurposes only.", 
    "kind": "native_callable"
  }
}

### sys.api_version

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### sys.byteorder

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### sys.call_tracing

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

call_tracing(func, args) -> object

Call func(*args), while tracing is enabled.  The tracing state is
saved, and restored afterwards.  This is intended to be called from
a debugger from a checkpoint, to recursively debug some other code.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "call_tracing(func, args) -> object\n\nCall func(*args), while tracing is enabled.  The tracing state is\nsaved, and restored afterwards.  This is intended to be called from\na debugger from a checkpoint, to recursively debug some other code.", 
    "kind": "native_callable"
  }
}

### sys.callstats

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

callstats() -> tuple of integers

Return a tuple of function call statistics, if CALL_PROFILE was defined
when Python was built.  Otherwise, return None.

When enabled, this function returns detailed, implementation-specific
details about the number of function calls executed. The return value is
a 11-tuple where the entries in the tuple are counts of:
0. all function calls
1. calls to PyFunction_Type objects
2. PyFunction calls that do not create an argument tuple
3. PyFunction calls that do not create an argument tuple
   and bypass PyEval_EvalCodeEx()
4. PyMethod calls
5. PyMethod calls on bound methods
6. PyType calls
7. PyCFunction calls
8. generator calls
9. All other calls
10. Number of stack pops performed by call_function()

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "callstats() -> tuple of integers\n\nReturn a tuple of function call statistics, if CALL_PROFILE was defined\nwhen Python was built.  Otherwise, return None.\n\nWhen enabled, this function returns detailed, implementation-specific\ndetails about the number of function calls executed. The return value is\na 11-tuple where the entries in the tuple are counts of:\n0. all function calls\n1. calls to PyFunction_Type objects\n2. PyFunction calls that do not create an argument tuple\n3. PyFunction calls that do not create an argument tuple\n   and bypass PyEval_EvalCodeEx()\n4. PyMethod calls\n5. PyMethod calls on bound methods\n6. PyType calls\n7. PyCFunction calls\n8. generator calls\n9. All other calls\n10. Number of stack pops performed by call_function()", 
    "kind": "native_callable"
  }
}

### sys.copyright

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### sys.displayhook

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

displayhook(object) -> None

Print an object to sys.stdout and also save it in __builtin__._


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "displayhook(object) -> None\n\nPrint an object to sys.stdout and also save it in __builtin__._\n", 
    "kind": "native_callable"
  }
}

### sys.dont_write_bytecode

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### sys.exc_clear

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

exc_clear() -> None

Clear global information on the current exception.  Subsequent calls to
exc_info() will return (None,None,None) until another exception is raised
in the current thread or the execution stack returns to a frame where
another exception is being handled.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "exc_clear() -> None\n\nClear global information on the current exception.  Subsequent calls to\nexc_info() will return (None,None,None) until another exception is raised\nin the current thread or the execution stack returns to a frame where\nanother exception is being handled.", 
    "kind": "native_callable"
  }
}

### sys.exc_info

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

exc_info() -> (type, value, traceback)

Return information about the most recent exception caught by an except
clause in the current stack frame or in an older stack frame.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "exc_info() -> (type, value, traceback)\n\nReturn information about the most recent exception caught by an except\nclause in the current stack frame or in an older stack frame.", 
    "kind": "native_callable"
  }
}

### sys.exc_type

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

### sys.exc_value

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "Queue.Empty"
}

### sys.excepthook

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

_BWExceptHook(*args) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "_BWExceptHook(*args) -> object\n", 
    "kind": "native_callable"
  }
}

### sys.exec_prefix

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### sys.executable

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### sys.exit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

exit([status])

Exit the interpreter by raising SystemExit(status).
If the status is omitted or None, it defaults to zero (i.e., success).
If the status is an integer, it will be used as the system exit status.
If it is another kind of object, it will be printed and the system
exit status will be one (i.e., failure).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "exit([status])\n\nExit the interpreter by raising SystemExit(status).\nIf the status is omitted or None, it defaults to zero (i.e., success).\nIf the status is an integer, it will be used as the system exit status.\nIf it is another kind of object, it will be printed and the system\nexit status will be one (i.e., failure).", 
    "kind": "native_callable"
  }
}

### sys.exitfunc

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
    "filename": "scripts/common/Lib/atexit.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### sys.float_repr_style

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### sys.getcheckinterval

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getcheckinterval() -> current check interval; see setcheckinterval().

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getcheckinterval() -> current check interval; see setcheckinterval().", 
    "kind": "native_callable"
  }
}

### sys.getdefaultencoding

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getdefaultencoding() -> string

Return the current default string encoding used by the Unicode 
implementation.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getdefaultencoding() -> string\n\nReturn the current default string encoding used by the Unicode \nimplementation.", 
    "kind": "native_callable"
  }
}

### sys.getfilesystemencoding

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getfilesystemencoding() -> string

Return the encoding used to convert Unicode filenames in
operating system filenames.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getfilesystemencoding() -> string\n\nReturn the encoding used to convert Unicode filenames in\noperating system filenames.", 
    "kind": "native_callable"
  }
}

### sys.getprofile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getprofile()

Return the profiling function set with sys.setprofile.
See the profiler chapter in the library manual.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getprofile()\n\nReturn the profiling function set with sys.setprofile.\nSee the profiler chapter in the library manual.", 
    "kind": "native_callable"
  }
}

### sys.getrecursionlimit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getrecursionlimit()

Return the current value of the recursion limit, the maximum depth
of the Python interpreter stack.  This limit prevents infinite
recursion from causing an overflow of the C stack and crashing Python.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getrecursionlimit()\n\nReturn the current value of the recursion limit, the maximum depth\nof the Python interpreter stack.  This limit prevents infinite\nrecursion from causing an overflow of the C stack and crashing Python.", 
    "kind": "native_callable"
  }
}

### sys.getrefcount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getrefcount(object) -> integer

Return the reference count of object.  The count returned is generally
one higher than you might expect, because it includes the (temporary)
reference as an argument to getrefcount().

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getrefcount(object) -> integer\n\nReturn the reference count of object.  The count returned is generally\none higher than you might expect, because it includes the (temporary)\nreference as an argument to getrefcount().", 
    "kind": "native_callable"
  }
}

### sys.getsizeof

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getsizeof(object, default) -> int

Return the size of object in bytes.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getsizeof(object, default) -> int\n\nReturn the size of object in bytes.", 
    "kind": "native_callable"
  }
}

### sys.gettrace

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gettrace()

Return the global debug tracing function set with sys.settrace.
See the debugger chapter in the library manual.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gettrace()\n\nReturn the global debug tracing function set with sys.settrace.\nSee the debugger chapter in the library manual.", 
    "kind": "native_callable"
  }
}

### sys.getwindowsversion

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getwindowsversion()

Return information about the running version of Windows as a named tuple.
The members are named: major, minor, build, platform, service_pack,
service_pack_major, service_pack_minor, suite_mask, and product_type. For
backward compatibility, only the first 5 items are available by indexing.
All elements are numbers, except service_pack which is a string. Platform
may be 0 for win32s, 1 for Windows 9x/ME, 2 for Windows NT/2000/XP/Vista/7,
3 for Windows CE. Product_type may be 1 for a workstation, 2 for a domain
controller, 3 for a server.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getwindowsversion()\n\nReturn information about the running version of Windows as a named tuple.\nThe members are named: major, minor, build, platform, service_pack,\nservice_pack_major, service_pack_minor, suite_mask, and product_type. For\nbackward compatibility, only the first 5 items are available by indexing.\nAll elements are numbers, except service_pack which is a string. Platform\nmay be 0 for win32s, 1 for Windows 9x/ME, 2 for Windows NT/2000/XP/Vista/7,\n3 for Windows CE. Product_type may be 1 for a workstation, 2 for a domain\ncontroller, 3 for a server.", 
    "kind": "native_callable"
  }
}

### sys.hexversion

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### sys.maxint

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### sys.maxunicode

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### sys.platform

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### sys.prefix

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### sys.py3kwarning

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### sys.setcheckinterval

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setcheckinterval(n)

Tell the Python interpreter to check for asynchronous events every
n instructions.  This also affects how often thread switches occur.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setcheckinterval(n)\n\nTell the Python interpreter to check for asynchronous events every\nn instructions.  This also affects how often thread switches occur.", 
    "kind": "native_callable"
  }
}

### sys.setprofile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setprofile(function)

Set the profiling function.  It will be called on each function call
and return.  See the profiler chapter in the library manual.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setprofile(function)\n\nSet the profiling function.  It will be called on each function call\nand return.  See the profiler chapter in the library manual.", 
    "kind": "native_callable"
  }
}

### sys.setrecursionlimit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setrecursionlimit(n)

Set the maximum depth of the Python interpreter stack to n.  This
limit prevents infinite recursion from causing an overflow of the C
stack and crashing Python.  The highest possible limit is platform-
dependent.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setrecursionlimit(n)\n\nSet the maximum depth of the Python interpreter stack to n.  This\nlimit prevents infinite recursion from causing an overflow of the C\nstack and crashing Python.  The highest possible limit is platform-\ndependent.", 
    "kind": "native_callable"
  }
}

### sys.settrace

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

settrace(function)

Set the global debug tracing function.  It will be called on each
function call.  See the debugger chapter in the library manual.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "settrace(function)\n\nSet the global debug tracing function.  It will be called on each\nfunction call.  See the debugger chapter in the library manual.", 
    "kind": "native_callable"
  }
}

### sys.stderr

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "real_stream", 
      "type": "BigWorld.PyOutputStream"
    }, 
    {
      "name": "capture_name", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.mods.mod_tcpserver_optimized.StreamProxy"
}

### sys.stdout

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "real_stream", 
      "type": "BigWorld.PyOutputStream"
    }, 
    {
      "name": "capture_name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "softspace", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.mods.mod_tcpserver_optimized.StreamProxy"
}

### sys.version

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### sys.winver

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- sys.exc_type — INHERITS → exceptions.Exception (Runtime class __bases__)
- sys — EXPOSES_RUNTIME_INSTANCE → Queue.Empty (Instance found in module global namespace)
- sys — EXPOSES_RUNTIME_INSTANCE → gui.mods.mod_tcpserver_optimized.StreamProxy (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:13Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 4 relationships.
