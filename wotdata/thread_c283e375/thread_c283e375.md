# thread runtime API

- Module: thread
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:20Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### thread

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

This module provides primitive operations to write multi-threaded programs.
The 'threading' module provides a more convenient interface.

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "LockType", 
    "_count", 
    "_local", 
    "allocate", 
    "allocate_lock", 
    "error", 
    "exit", 
    "exit_thread", 
    "get_ident", 
    "interrupt_main", 
    "stack_size", 
    "start_new", 
    "start_new_thread"
  ]
}

### thread.LockType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

A lock object is a synchronization primitive.  To create a lock,
call the PyThread_allocate_lock() function.  Methods are:

acquire() -- lock the lock, possibly blocking until it can be obtained
release() -- unlock of the lock
locked() -- test whether the lock is currently locked

A lock is not owned by the thread that locked it; another thread may
unlock it.  A thread attempting to lock a lock that it has already locked
will block until another thread unlocks it.  Deadlocks may ensue.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "acquire", 
    "acquire_lock", 
    "locked", 
    "locked_lock", 
    "release", 
    "release_lock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### thread._count

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

_count() -> integer

Return the number of currently running Python threads, excluding 
the main thread. The returned number comprises all threads created
through `start_new_thread()` as well as `threading.Thread`, and not
yet finished.

This function is meant for internal and specialized purposes only.
In most applications `threading.enumerate()` should be used instead.

Attributes JSON:
{
  "callable": true
}

### thread._local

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

### thread.allocate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

Attributes JSON:
{
  "callable": true
}

### thread.allocate_lock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

Attributes JSON:
{
  "callable": true
}

### thread.error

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

### thread.exit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

exit()
(exit_thread() is an obsolete synonym)

This is synonymous to ``raise SystemExit''.  It will cause the current
thread to exit silently unless the exception is caught.

Attributes JSON:
{
  "callable": true
}

### thread.exit_thread

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

exit()
(exit_thread() is an obsolete synonym)

This is synonymous to ``raise SystemExit''.  It will cause the current
thread to exit silently unless the exception is caught.

Attributes JSON:
{
  "callable": true
}

### thread.get_ident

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

### thread.interrupt_main

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

interrupt_main()

Raise a KeyboardInterrupt in the main thread.
A subthread can use this function to interrupt the main thread.

Attributes JSON:
{
  "callable": true
}

### thread.stack_size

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

### thread.start_new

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

### thread.start_new_thread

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- thread.LockType — INHERITS → __builtin__.object (Runtime class __bases__)
- thread._local — INHERITS → __builtin__.object (Runtime class __bases__)
- thread.error — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:49Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 3 relationships.
