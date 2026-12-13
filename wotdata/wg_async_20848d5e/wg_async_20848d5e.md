# wg_async runtime API

- Module: wg_async
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:27Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### wg_async

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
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
  "attribute_count": 9, 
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
  "owner_class": "wg_async.AsyncEvent"
}

### wg_async.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent"
}

### wg_async.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent"
}

### wg_async.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent"
}

### wg_async.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent"
}

### wg_async.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncEvent"
}

### wg_async.AsyncObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "wg_async.AsyncObject"
}

### wg_async.AsyncObject._register_cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncObject"
}

### wg_async.AsyncQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "wg_async.AsyncQueue"
}

### wg_async.AsyncQueue.dequeue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncQueue"
}

### wg_async.AsyncQueue.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncQueue"
}

### wg_async.AsyncQueue.enqueue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncQueue"
}

### wg_async.AsyncQueue.throw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncQueue"
}

### wg_async.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 8, 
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
  "owner_class": "wg_async.AsyncScope"
}

### wg_async.AsyncScope.registerObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncScope"
}

### wg_async.AsyncSemaphore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "wg_async.AsyncSemaphore"
}

### wg_async.AsyncSemaphore.acquire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncSemaphore"
}

### wg_async.AsyncSemaphore.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncSemaphore"
}

### wg_async.AsyncSemaphore.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async.AsyncSemaphore"
}

### wg_async.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "callable": true
}

### wg_async.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.LOG_DEBUG_DEV_NICE

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 2, 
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
  "attribute_count": 6, 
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
  "owner_class": "wg_async._AlwaysReadyFuture"
}

### wg_async._AsyncExecutor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "wg_async._AsyncExecutor"
}

### wg_async._AsyncExecutor._AsyncExecutor__step

- Kind: method
- Signature: (self, next, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._AsyncExecutor"
}

### wg_async._AsyncExecutor.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._AsyncExecutor"
}

### wg_async._BrokenPromiseResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "wg_async._BrokenPromiseResult"
}

### wg_async._ExpiredPromiseResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "wg_async._ExpiredPromiseResult"
}

### wg_async._FulfilledPromiseResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "wg_async._FulfilledPromiseResult"
}

### wg_async._Future

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "owner_class": "wg_async._Future"
}

### wg_async._Future._Future__expire

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future"
}

### wg_async._Future._confirm_cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future"
}

### wg_async._Future.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future"
}

### wg_async._Future.set_result

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future"
}

### wg_async._Future.set_timeout

- Kind: method
- Signature: (self, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future"
}

### wg_async._Future.then

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Future"
}

### wg_async._Promise

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "owner_class": "wg_async._Promise"
}

### wg_async._Promise.get_future

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Promise"
}

### wg_async._Promise.set_cancel_handler

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Promise"
}

### wg_async._Promise.set_exception

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Promise"
}

### wg_async._Promise.set_value

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "wg_async._Promise"
}

### wg_async._logReachedMaxTicksToDelay

- Kind: function
- Signature: (logID, maxTicksToDelay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.await_deferred

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.delay

- Kind: function
- Signature: (timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.delayWhileTickPending

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.delayable

- Kind: function
- Signature: (maxTicksToDelay=1, timeout=0.105, minTimeout=0.1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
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
  "callable": true
}

### wg_async.distributeLoopOverTicks2

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.forwardAsFuture

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.isWgAsync

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.isgeneratorfunction

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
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
  "callable": true
}

### wg_async.prepare

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.raise_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.resignTickIfRequired

- Kind: function
- Signature: (timeout=0.101)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.wg_return

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### wg_async.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:38:27Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 61 relationships.
