# debug_utils runtime API

- Module: debug_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:58Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### debug_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "BigWorld", 
    "CRITICAL_ERROR", 
    "CURRENT_REALM", 
    "CriticalError", 
    "GCDUMP_CROWBAR_SWITCH", 
    "HandledError", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "LEAKS_DETECTOR_MAX_EXECUTION_TIME", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_DEBUG_DEV_NICE", 
    "LOG_ERROR", 
    "LOG_ERROR_DEV", 
    "LOG_EXPECTED_EXCEPTION", 
    "LOG_LEVEL", 
    "LOG_NOTE", 
    "LOG_OBSOLETE", 
    "LOG_SENTRY", 
    "LOG_UNEXPECTED", 
    "LOG_WARNING", 
    "LOG_WRAPPED_CURRENT_EXCEPTION", 
    "LOG_WRONG_CLIENT", 
    "RLock", 
    "SentryError", 
    "_LogWrapper", 
    "_PLAIN_LEVEL_CATEGORIES", 
    "_addTagsToMsg", 
    "_doLog", 
    "_doLogFmt", 
    "_g_logLock", 
    "_g_logMapping", 
    "_logLevel", 
    "_makeMsgHeader", 
    "_src_file_trim_to", 
    "absolute_import", 
    "contextmanager", 
    "defaultdict", 
    "deprecated", 
    "disabled", 
    "disabled_if", 
    "dump_garbage", 
    "dump_garbage_2", 
    "excepthook", 
    "gcDump", 
    "init", 
    "initMemoryLeaksLogging", 
    "inspect", 
    "listitems", 
    "lzip", 
    "makeFuncLocationString", 
    "makeVehicleLogTag", 
    "memoryLeaksSafeDump", 
    "printConnections", 
    "printProcesses", 
    "print_function", 
    "re", 
    "subprocess", 
    "suppress", 
    "sys", 
    "time", 
    "trace", 
    "traceCalls", 
    "traceMethodCalls", 
    "traceback", 
    "unicode", 
    "verify", 
    "viewitems", 
    "warn_explicit", 
    "wg_extract_stack", 
    "wraps", 
    "xrange"
  ]
}

### debug_utils.CRITICAL_ERROR

- Kind: function
- Signature: (msg, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### debug_utils.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### debug_utils.CriticalError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### debug_utils.GCDUMP_CROWBAR_SWITCH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### debug_utils.HandledError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### debug_utils.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### debug_utils.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### debug_utils.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### debug_utils.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### debug_utils.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### debug_utils.LEAKS_DETECTOR_MAX_EXECUTION_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### debug_utils.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### debug_utils.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### debug_utils.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### debug_utils.LOG_DEBUG_DEV_NICE

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### debug_utils.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### debug_utils.LOG_ERROR_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### debug_utils.LOG_EXPECTED_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.LOG_LEVEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CT", 
    "DEV", 
    "RELEASE", 
    "ST", 
    "SVR_RELEASE"
  ], 
  "bases": []
}

### debug_utils.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### debug_utils.LOG_OBSOLETE

- Kind: function
- Signature: (msg, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### debug_utils.LOG_SENTRY

- Kind: function
- Signature: (msg, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### debug_utils.LOG_UNEXPECTED

- Kind: function
- Signature: (msg, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### debug_utils.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### debug_utils.LOG_WRAPPED_CURRENT_EXCEPTION

- Kind: function
- Signature: (wrapperName, orgName, orgSource, orgLineno)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "wrapperName", 
      "orgName", 
      "orgSource", 
      "orgLineno"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.LOG_WRONG_CLIENT

- Kind: function
- Signature: (entity, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entity"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### debug_utils.RLock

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
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### debug_utils.SentryError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### debug_utils._LogWrapper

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

### debug_utils._addTagsToMsg

- Kind: function
- Signature: (tags, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tags", 
      "msg"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils._doLog

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "category", 
      "msg", 
      "args", 
      "kwargs", 
      "frameDepth"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "", 
      "", 
      "2"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils._doLogFmt

- Kind: function
- Signature: (prefix, fmt, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prefix", 
      "fmt"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### debug_utils._g_logLock

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_RLock__owner", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_RLock__count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_RLock__block", 
      "type": "thread.lock"
    }
  ], 
  "class": "threading._RLock"
}

### debug_utils._logLevel

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### debug_utils._makeMsgHeader

- Kind: function
- Signature: (frame)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "frame"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.contextmanager

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### debug_utils.deprecated

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.disabled

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.disabled_if

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "checker", 
      "msg"
    ], 
    "code_flags": 81923, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.dump_garbage

- Kind: function
- Signature: (source=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.dump_garbage_2

- Kind: function
- Signature: (verbose=True, generation=2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "verbose", 
      "generation"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "True", 
      "2"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.gcDump

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/GarbageCollectionDebug.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.initMemoryLeaksLogging

- Kind: function
- Signature: (repeatOffset=300)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "repeatOffset"
    ], 
    "code_flags": 81923, 
    "defaults": [
      "300"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.lzip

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

### debug_utils.makeFuncLocationString

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.makeVehicleLogTag

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.memoryLeaksSafeDump

- Kind: function
- Signature: (id, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "id", 
      "_"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.printConnections

- Kind: function
- Signature: (ports)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ports"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.printProcesses

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.suppress

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### debug_utils.trace

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.traceCalls

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.traceMethodCalls

- Kind: function
- Signature: (obj, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### debug_utils.unicode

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

### debug_utils.verify

- Kind: function
- Signature: (expression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "expression"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### debug_utils.warn_explicit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Low-level inferface to warnings functionality.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Low-level inferface to warnings functionality.", 
    "kind": "native_callable"
  }
}

### debug_utils.wg_extract_stack

- Kind: function
- Signature: (f=, limit=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "f", 
      "limit"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### debug_utils.xrange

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- debug_utils.CriticalError — INHERITS → exceptions.BaseException (Runtime class __bases__)
- debug_utils.HandledError — INHERITS → exceptions.BaseException (Runtime class __bases__)
- debug_utils.SentryError — INHERITS → exceptions.BaseException (Runtime class __bases__)
- debug_utils._LogWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- debug_utils.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- debug_utils.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- debug_utils.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- debug_utils — EXPOSES_RUNTIME_INSTANCE → threading._RLock (Instance found in module global namespace)
- debug_utils — IMPORTS → BigWorld (Runtime module namespace reference)
- debug_utils — IMPORTS → excepthook (Runtime module namespace reference)
- debug_utils — IMPORTS → inspect (Runtime module namespace reference)
- debug_utils — IMPORTS → re (Runtime module namespace reference)
- debug_utils — IMPORTS → subprocess (Runtime module namespace reference)
- debug_utils — IMPORTS → sys (Runtime module namespace reference)
- debug_utils — IMPORTS → time (Runtime module namespace reference)
- debug_utils — IMPORTS → traceback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:58Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 16 relationships.
