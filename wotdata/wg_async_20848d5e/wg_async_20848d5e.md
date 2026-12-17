# wg_async runtime API

- Module: wg_async
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:54Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### wg_async

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncObject", 
    "AsyncQueue", 
    "AsyncReturn", 
    "AsyncScope", 
    "AsyncSemaphore", 
    "BigWorld", 
    "BrokenPromiseError", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_DEBUG_DEV_NICE", 
    "LOG_WARNING", 
    "SoftException", 
    "TimeoutError", 
    "_AlwaysReadyFuture", 
    "_AsyncExecutor", 
    "_BrokenPromiseResult", 
    "_ExpiredPromiseResult", 
    "_FulfilledPromiseResult", 
    "_Future", 
    "_Promise", 
    "_g_alwaysReadyFuture", 
    "_logReachedMaxTicksToDelay", 
    "absolute_import", 
    "await_callback", 
    "await_deferred", 
    "delay", 
    "delayWhileTickPending", 
    "delayable", 
    "deque", 
    "distributeLoopOverTicks", 
    "distributeLoopOverTicks2", 
    "division", 
    "forwardAsFuture", 
    "isWgAsync", 
    "isgeneratorfunction", 
    "partial", 
    "post", 
    "prepare", 
    "raise_", 
    "resignTickIfRequired", 
    "safeCancelCallback", 
    "sys", 
    "time", 
    "weakref", 
    "wg_async", 
    "wg_await", 
    "wg_return", 
    "wraps", 
    "xrange"
  ]
}

### wg_async.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### wg_async.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cancel", 
    "_register_cancel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async.AsyncObject._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncObject._register_cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cancel", 
    "dequeue", 
    "destroy", 
    "enqueue", 
    "throw"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### wg_async.AsyncQueue._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncQueue.dequeue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncQueue.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncQueue.enqueue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncQueue.throw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncQueue", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "type", 
      "value", 
      "traceback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### wg_async.AsyncScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async.AsyncScope.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncScope", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncScope.registerObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncSemaphore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cancel", 
    "acquire", 
    "destroy", 
    "release"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### wg_async.AsyncSemaphore._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncSemaphore.acquire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncSemaphore.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.AsyncSemaphore.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### wg_async.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### wg_async.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### wg_async.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### wg_async.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### wg_async.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### wg_async.LOG_CURRENT_EXCEPTION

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

### wg_async.LOG_DEBUG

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

### wg_async.LOG_DEBUG_DEV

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

### wg_async.LOG_DEBUG_DEV_NICE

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

### wg_async.LOG_WARNING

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

### wg_async.SoftException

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

### wg_async.TimeoutError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### wg_async._AlwaysReadyFuture

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AlwaysReadyFuture__result", 
    "then"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async._AlwaysReadyFuture.then

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._AlwaysReadyFuture", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._AsyncExecutor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_AsyncExecutor__gen", 
    "_AsyncExecutor__promise", 
    "_AsyncExecutor__resume", 
    "_AsyncExecutor__step", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async._AsyncExecutor._AsyncExecutor__resume

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._AsyncExecutor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._AsyncExecutor._AsyncExecutor__step

- Kind: method
- Signature: (self, next, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._AsyncExecutor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "next"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### wg_async._AsyncExecutor.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._AsyncExecutor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._BrokenPromiseResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BrokenPromiseResult__context", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async._BrokenPromiseResult.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._BrokenPromiseResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._ExpiredPromiseResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async._ExpiredPromiseResult.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._ExpiredPromiseResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._FulfilledPromiseResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FulfilledPromiseResult__exc_info", 
    "_FulfilledPromiseResult__value", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async._FulfilledPromiseResult.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._FulfilledPromiseResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Future

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Future__callback", 
    "_Future__callback_set", 
    "_Future__cancel_timeout", 
    "_Future__expire", 
    "_Future__promise", 
    "_Future__result", 
    "_Future__result_set", 
    "_Future__timerID", 
    "_confirm_cancel", 
    "cancel", 
    "set_result", 
    "set_timeout", 
    "then"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async._Future._Future__cancel_timeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Future._Future__expire

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### wg_async._Future._confirm_cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Future.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Future.set_result

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Future.set_timeout

- Kind: method
- Signature: (self, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Future.then

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Promise

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Promise__cancel", 
    "_Promise__cancelled", 
    "_Promise__context", 
    "_Promise__exc_info", 
    "_Promise__future", 
    "_Promise__future_set", 
    "_Promise__value", 
    "_Promise__value_set", 
    "cancel", 
    "get_future", 
    "set_cancel_handler", 
    "set_exception", 
    "set_value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async._Promise.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Promise", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Promise.get_future

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Promise", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Promise.set_cancel_handler

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Promise", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Promise.set_exception

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Promise", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "type", 
      "value", 
      "traceback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._Promise.set_value

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Promise", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async._logReachedMaxTicksToDelay

- Kind: function
- Signature: (logID, maxTicksToDelay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "logID", 
      "maxTicksToDelay"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.await_deferred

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.delay

- Kind: function
- Signature: (timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.delayWhileTickPending

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### wg_async.delayable

- Kind: function
- Signature: (maxTicksToDelay=1, timeout=0.105, minTimeout=0.1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "maxTicksToDelay", 
      "timeout", 
      "minTimeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "1", 
      "0.105", 
      "0.1"
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async.distributeLoopOverTicks

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### wg_async.distributeLoopOverTicks2

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### wg_async.forwardAsFuture

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.isWgAsync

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.isgeneratorfunction

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### wg_async.post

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.prepare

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.raise_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tp", 
      "value", 
      "tb"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "<string>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.resignTickIfRequired

- Kind: function
- Signature: (timeout=0.101)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.101"
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callbackID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.wg_return

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### wg_async.wraps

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

### wg_async.xrange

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

- wg_async.AsyncEvent — DECLARES_METHOD → wg_async.AsyncEvent._cancel (Runtime class dictionary)
- wg_async.AsyncEvent — DECLARES_METHOD → wg_async.AsyncEvent.clear (Runtime class dictionary)
- wg_async.AsyncEvent — DECLARES_METHOD → wg_async.AsyncEvent.destroy (Runtime class dictionary)
- wg_async.AsyncEvent — DECLARES_METHOD → wg_async.AsyncEvent.is_set (Runtime class dictionary)
- wg_async.AsyncEvent — DECLARES_METHOD → wg_async.AsyncEvent.set (Runtime class dictionary)
- wg_async.AsyncEvent — DECLARES_METHOD → wg_async.AsyncEvent.wait (Runtime class dictionary)
- wg_async.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- wg_async.AsyncObject — DECLARES_METHOD → wg_async.AsyncObject._cancel (Runtime class dictionary)
- wg_async.AsyncObject — DECLARES_METHOD → wg_async.AsyncObject._register_cancel (Runtime class dictionary)
- wg_async.AsyncObject — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async.AsyncQueue — DECLARES_METHOD → wg_async.AsyncQueue._cancel (Runtime class dictionary)
- wg_async.AsyncQueue — DECLARES_METHOD → wg_async.AsyncQueue.dequeue (Runtime class dictionary)
- wg_async.AsyncQueue — DECLARES_METHOD → wg_async.AsyncQueue.destroy (Runtime class dictionary)
- wg_async.AsyncQueue — DECLARES_METHOD → wg_async.AsyncQueue.enqueue (Runtime class dictionary)
- wg_async.AsyncQueue — DECLARES_METHOD → wg_async.AsyncQueue.throw (Runtime class dictionary)
- wg_async.AsyncQueue — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- wg_async.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- wg_async.AsyncScope — DECLARES_METHOD → wg_async.AsyncScope.destroy (Runtime class dictionary)
- wg_async.AsyncScope — DECLARES_METHOD → wg_async.AsyncScope.registerObject (Runtime class dictionary)
- wg_async.AsyncScope — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async.AsyncSemaphore — DECLARES_METHOD → wg_async.AsyncSemaphore._cancel (Runtime class dictionary)
- wg_async.AsyncSemaphore — DECLARES_METHOD → wg_async.AsyncSemaphore.acquire (Runtime class dictionary)
- wg_async.AsyncSemaphore — DECLARES_METHOD → wg_async.AsyncSemaphore.destroy (Runtime class dictionary)
- wg_async.AsyncSemaphore — DECLARES_METHOD → wg_async.AsyncSemaphore.release (Runtime class dictionary)
- wg_async.AsyncSemaphore — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- wg_async.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- wg_async.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- wg_async.TimeoutError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- wg_async._AlwaysReadyFuture — DECLARES_METHOD → wg_async._AlwaysReadyFuture.then (Runtime class dictionary)
- wg_async._AlwaysReadyFuture — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async._AsyncExecutor — DECLARES_METHOD → wg_async._AsyncExecutor._AsyncExecutor__resume (Runtime class dictionary)
- wg_async._AsyncExecutor — DECLARES_METHOD → wg_async._AsyncExecutor._AsyncExecutor__step (Runtime class dictionary)
- wg_async._AsyncExecutor — DECLARES_METHOD → wg_async._AsyncExecutor.start (Runtime class dictionary)
- wg_async._AsyncExecutor — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async._BrokenPromiseResult — DECLARES_METHOD → wg_async._BrokenPromiseResult.get (Runtime class dictionary)
- wg_async._BrokenPromiseResult — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async._ExpiredPromiseResult — DECLARES_METHOD → wg_async._ExpiredPromiseResult.get (Runtime class dictionary)
- wg_async._ExpiredPromiseResult — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async._FulfilledPromiseResult — DECLARES_METHOD → wg_async._FulfilledPromiseResult.get (Runtime class dictionary)
- wg_async._FulfilledPromiseResult — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async._Future — DECLARES_METHOD → wg_async._Future._Future__cancel_timeout (Runtime class dictionary)
- wg_async._Future — DECLARES_METHOD → wg_async._Future._Future__expire (Runtime class dictionary)
- wg_async._Future — DECLARES_METHOD → wg_async._Future._confirm_cancel (Runtime class dictionary)
- wg_async._Future — DECLARES_METHOD → wg_async._Future.cancel (Runtime class dictionary)
- wg_async._Future — DECLARES_METHOD → wg_async._Future.set_result (Runtime class dictionary)
- wg_async._Future — DECLARES_METHOD → wg_async._Future.set_timeout (Runtime class dictionary)
- wg_async._Future — DECLARES_METHOD → wg_async._Future.then (Runtime class dictionary)
- wg_async._Future — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async._Promise — DECLARES_METHOD → wg_async._Promise.cancel (Runtime class dictionary)
- wg_async._Promise — DECLARES_METHOD → wg_async._Promise.get_future (Runtime class dictionary)
- wg_async._Promise — DECLARES_METHOD → wg_async._Promise.set_cancel_handler (Runtime class dictionary)
- wg_async._Promise — DECLARES_METHOD → wg_async._Promise.set_exception (Runtime class dictionary)
- wg_async._Promise — DECLARES_METHOD → wg_async._Promise.set_value (Runtime class dictionary)
- wg_async._Promise — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- wg_async — IMPORTS → BigWorld (Runtime module namespace reference)
- wg_async — IMPORTS → sys (Runtime module namespace reference)
- wg_async — IMPORTS → time (Runtime module namespace reference)
- wg_async — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:54Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 61 relationships.
