# threading runtime API

- Module: threading
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:21Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### threading

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "BoundedSemaphore", 
    "Condition", 
    "Event", 
    "Lock", 
    "RLock", 
    "Semaphore", 
    "Thread", 
    "ThreadError", 
    "Timer", 
    "_BoundedSemaphore", 
    "_Condition", 
    "_DummyThread", 
    "_Event", 
    "_MainThread", 
    "_RLock", 
    "_Semaphore", 
    "_Timer", 
    "_VERBOSE", 
    "_Verbose", 
    "_active", 
    "_active_limbo_lock", 
    "_after_fork", 
    "_allocate_lock", 
    "_count", 
    "_counter", 
    "_deque", 
    "_enumerate", 
    "_format_exc", 
    "_get_ident", 
    "_limbo", 
    "_newname", 
    "_pickSomeNonDaemonThread", 
    "_profile_hook", 
    "_shutdown", 
    "_sleep", 
    "_start_new_thread", 
    "_sys", 
    "_test", 
    "_time", 
    "_trace_hook", 
    "activeCount", 
    "active_count", 
    "currentThread", 
    "current_thread", 
    "enumerate", 
    "local", 
    "setprofile", 
    "settrace", 
    "stack_size", 
    "warnings"
  ]
}

### threading.BoundedSemaphore

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.Condition

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.Event

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.Lock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

Attributes JSON:
{
  "callable": true
}

### threading.RLock

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.Semaphore

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.Thread

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_Thread__bootstrap", 
    "_Thread__bootstrap_inner", 
    "_Thread__delete", 
    "_Thread__exc_clear", 
    "_Thread__exc_info", 
    "_Thread__initialized", 
    "_Thread__stop", 
    "_block", 
    "_reset_internal_locks", 
    "_set_daemon", 
    "_set_ident", 
    "daemon", 
    "getName", 
    "ident", 
    "isAlive", 
    "isDaemon", 
    "is_alive", 
    "join", 
    "name", 
    "run", 
    "setDaemon", 
    "setName", 
    "start"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### threading.Thread._Thread__bootstrap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread._Thread__bootstrap_inner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread._Thread__delete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread._Thread__exc_clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exc_clear() -> None

Clear global information on the current exception.  Subsequent calls to
exc_info() will return (None,None,None) until another exception is raised
in the current thread or the execution stack returns to a frame where
another exception is being handled.

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread._Thread__exc_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exc_info() -> (type, value, traceback)

Return information about the most recent exception caught by an except
clause in the current stack frame or in an older stack frame.

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread._Thread__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread._block

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "threading.Thread"
}

### threading.Thread._reset_internal_locks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread._set_daemon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread._set_ident

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread.daemon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "threading.Thread"
}

### threading.Thread.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread.ident

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "threading.Thread"
}

### threading.Thread.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread.isDaemon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread.is_alive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "threading.Thread"
}

### threading.Thread.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread.setDaemon

- Kind: method
- Signature: (self, daemonic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread.setName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.Thread.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading.Thread"
}

### threading.ThreadError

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

### threading.Timer

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading._BoundedSemaphore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "release"
  ], 
  "bases": [
    "threading._Semaphore"
  ]
}

### threading._BoundedSemaphore.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._BoundedSemaphore"
}

### threading._Condition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_acquire_restore", 
    "_is_owned", 
    "_release_save", 
    "notify", 
    "notifyAll", 
    "notify_all", 
    "wait"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### threading._Condition._acquire_restore

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Condition"
}

### threading._Condition._is_owned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Condition"
}

### threading._Condition._release_save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Condition"
}

### threading._Condition.notify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Condition"
}

### threading._Condition.notifyAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Condition"
}

### threading._Condition.notify_all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Condition"
}

### threading._Condition.wait

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Condition"
}

### threading._DummyThread

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_set_daemon", 
    "join"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### threading._DummyThread._set_daemon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._DummyThread"
}

### threading._DummyThread.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._DummyThread"
}

### threading._Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_reset_internal_locks", 
    "clear", 
    "isSet", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### threading._Event._reset_internal_locks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Event"
}

### threading._Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Event"
}

### threading._Event.isSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Event"
}

### threading._Event.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Event"
}

### threading._Event.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Event"
}

### threading._Event.wait

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Event"
}

### threading._MainThread

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_exitfunc", 
    "_finalize", 
    "_set_daemon"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### threading._MainThread._exitfunc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._MainThread"
}

### threading._MainThread._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._MainThread"
}

### threading._MainThread._set_daemon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._MainThread"
}

### threading._RLock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_acquire_restore", 
    "_is_owned", 
    "_release_save", 
    "acquire", 
    "release"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### threading._RLock._acquire_restore

- Kind: method
- Signature: (self, count_owner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._RLock"
}

### threading._RLock._is_owned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._RLock"
}

### threading._RLock._release_save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._RLock"
}

### threading._RLock.acquire

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._RLock"
}

### threading._RLock.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._RLock"
}

### threading._Semaphore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "acquire", 
    "release"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### threading._Semaphore.acquire

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Semaphore"
}

### threading._Semaphore.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Semaphore"
}

### threading._Timer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "cancel", 
    "run"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### threading._Timer.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Timer"
}

### threading._Timer.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Timer"
}

### threading._VERBOSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### threading._Verbose

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_note"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### threading._Verbose._note

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "threading._Verbose"
}

### threading._after_fork

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading._allocate_lock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

Attributes JSON:
{
  "callable": true
}

### threading._count

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

count(start=0, step=1) --> count object

Return a count object whose .next() method returns consecutive values.
Equivalent to:

    def count(firstval=0, step=1):
        x = firstval
        while 1:
            yield x
            x += step


Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### threading._deque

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

### threading._enumerate

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading._format_exc

- Kind: function
- Signature: (limit=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading._get_ident

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

get_ident() -> integer

Return a non-zero integer that uniquely identifies the current thread
amongst other threads that exist simultaneously.
This may be used to identify per-thread resources.
Even though on some platforms threads identities may appear to be
allocated consecutive numbers starting at 1, this behavior should not
be relied upon, and the number should be seen purely as a magic cookie.
A thread's identity may be reused for another thread after it exits.

Attributes JSON:
{
  "callable": true
}

### threading._newname

- Kind: function
- Signature: (template=Thread-%d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading._pickSomeNonDaemonThread

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading._profile_hook

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### threading._shutdown

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading._sleep

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sleep(seconds)

Delay execution for a given number of seconds.  The argument may be
a floating point number for subsecond precision.

Attributes JSON:
{
  "callable": true
}

### threading._start_new_thread

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

start_new_thread(function, args[, kwargs])
(start_new() is an obsolete synonym)

Start a new thread and return its identifier.  The thread will call the
function with positional arguments from the tuple args and keyword arguments
taken from the optional dictionary kwargs.  The thread exits when the
function returns; the return value is ignored.  The thread will also exit
when the function raises an unhandled exception; a stack trace will be
printed unless the exception is SystemExit.


Attributes JSON:
{
  "callable": true
}

### threading._test

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading._time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true
}

### threading._trace_hook

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### threading.activeCount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.active_count

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.currentThread

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.current_thread

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.enumerate

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.local

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Thread-local data

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### threading.setprofile

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.settrace

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### threading.stack_size

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

stack_size([size]) -> size

Return the thread stack size used when creating new threads.  The
optional size argument specifies the stack size (in bytes) to be used
for subsequently created threads, and must be 0 (use platform or
configured default) or a positive integer value of at least 32,768 (32k).
If changing the thread stack size is unsupported, a ThreadError
exception is raised.  If the specified size is invalid, a ValueError
exception is raised, and the stack size is unmodified.  32k bytes
 currently the minimum supported stack size value to guarantee
sufficient stack space for the interpreter itself.

Note that some platforms may have particular restrictions on values for
the stack size, such as requiring a minimum stack size larger than 32kB or
requiring allocation in multiples of the system memory page size
- platform documentation should be referred to for more information
(4kB pages are common; using multiples of 4096 for the stack size is
the suggested approach in the absence of more specific information).

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- threading.ThreadError — INHERITS → exceptions.Exception (Runtime class __bases__)
- threading.Thread — DECLARES_METHOD → threading.Thread._Thread__bootstrap (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread._Thread__bootstrap_inner (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread._Thread__delete (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread._Thread__exc_clear (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread._Thread__exc_info (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread._Thread__stop (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread._reset_internal_locks (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread._set_daemon (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread._set_ident (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread.getName (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread.isAlive (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread.isDaemon (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread.is_alive (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread.join (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread.run (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread.setDaemon (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread.setName (Runtime class dictionary)
- threading.Thread — DECLARES_METHOD → threading.Thread.start (Runtime class dictionary)
- threading.Thread — DECLARES_PROPERTY → threading.Thread._block (Runtime property descriptor)
- threading.Thread — DECLARES_PROPERTY → threading.Thread.daemon (Runtime property descriptor)
- threading.Thread — DECLARES_PROPERTY → threading.Thread.ident (Runtime property descriptor)
- threading.Thread — DECLARES_PROPERTY → threading.Thread.name (Runtime property descriptor)
- threading.Thread — INHERITS → threading._Verbose (Runtime class __bases__)
- threading._BoundedSemaphore — DECLARES_METHOD → threading._BoundedSemaphore.release (Runtime class dictionary)
- threading._BoundedSemaphore — INHERITS → threading._Semaphore (Runtime class __bases__)
- threading._Condition — DECLARES_METHOD → threading._Condition._acquire_restore (Runtime class dictionary)
- threading._Condition — DECLARES_METHOD → threading._Condition._is_owned (Runtime class dictionary)
- threading._Condition — DECLARES_METHOD → threading._Condition._release_save (Runtime class dictionary)
- threading._Condition — DECLARES_METHOD → threading._Condition.notify (Runtime class dictionary)
- threading._Condition — DECLARES_METHOD → threading._Condition.notifyAll (Runtime class dictionary)
- threading._Condition — DECLARES_METHOD → threading._Condition.notify_all (Runtime class dictionary)
- threading._Condition — DECLARES_METHOD → threading._Condition.wait (Runtime class dictionary)
- threading._Condition — INHERITS → threading._Verbose (Runtime class __bases__)
- threading._DummyThread — DECLARES_METHOD → threading._DummyThread._set_daemon (Runtime class dictionary)
- threading._DummyThread — DECLARES_METHOD → threading._DummyThread.join (Runtime class dictionary)
- threading._DummyThread — INHERITS → threading.Thread (Runtime class __bases__)
- threading._Event — DECLARES_METHOD → threading._Event._reset_internal_locks (Runtime class dictionary)
- threading._Event — DECLARES_METHOD → threading._Event.clear (Runtime class dictionary)
- threading._Event — DECLARES_METHOD → threading._Event.isSet (Runtime class dictionary)
- threading._Event — DECLARES_METHOD → threading._Event.is_set (Runtime class dictionary)
- threading._Event — DECLARES_METHOD → threading._Event.set (Runtime class dictionary)
- threading._Event — DECLARES_METHOD → threading._Event.wait (Runtime class dictionary)
- threading._Event — INHERITS → threading._Verbose (Runtime class __bases__)
- threading._MainThread — DECLARES_METHOD → threading._MainThread._exitfunc (Runtime class dictionary)
- threading._MainThread — DECLARES_METHOD → threading._MainThread._finalize (Runtime class dictionary)
- threading._MainThread — DECLARES_METHOD → threading._MainThread._set_daemon (Runtime class dictionary)
- threading._MainThread — INHERITS → threading.Thread (Runtime class __bases__)
- threading._RLock — DECLARES_METHOD → threading._RLock._acquire_restore (Runtime class dictionary)
- threading._RLock — DECLARES_METHOD → threading._RLock._is_owned (Runtime class dictionary)
- threading._RLock — DECLARES_METHOD → threading._RLock._release_save (Runtime class dictionary)
- threading._RLock — DECLARES_METHOD → threading._RLock.acquire (Runtime class dictionary)
- threading._RLock — DECLARES_METHOD → threading._RLock.release (Runtime class dictionary)
- threading._RLock — INHERITS → threading._Verbose (Runtime class __bases__)
- threading._Semaphore — DECLARES_METHOD → threading._Semaphore.acquire (Runtime class dictionary)
- threading._Semaphore — DECLARES_METHOD → threading._Semaphore.release (Runtime class dictionary)
- threading._Semaphore — INHERITS → threading._Verbose (Runtime class __bases__)
- threading._Timer — DECLARES_METHOD → threading._Timer.cancel (Runtime class dictionary)
- threading._Timer — DECLARES_METHOD → threading._Timer.run (Runtime class dictionary)
- threading._Timer — INHERITS → threading.Thread (Runtime class __bases__)
- threading._Verbose — DECLARES_METHOD → threading._Verbose._note (Runtime class dictionary)
- threading._Verbose — INHERITS → __builtin__.object (Runtime class __bases__)
- threading._count — INHERITS → __builtin__.object (Runtime class __bases__)
- threading._deque — INHERITS → __builtin__.object (Runtime class __bases__)
- threading.local — INHERITS → __builtin__.object (Runtime class __bases__)
- threading — IMPORTS → sys (Runtime module namespace reference)
- threading — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:49Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 67 relationships.
