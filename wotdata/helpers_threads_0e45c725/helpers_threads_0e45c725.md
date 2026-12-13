# helpers.threads runtime API

- Module: helpers.threads
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:23Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### helpers.threads

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "INFINITE_QUEUE_SIZE", 
    "Job", 
    "PriorityQueue", 
    "QueueEmptyError", 
    "TerminateJob", 
    "ThreadPool", 
    "Worker", 
    "_DEFAULT_PRIORITY", 
    "_LOW_PRIORITY", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "threading", 
    "time", 
    "weakref", 
    "xrange"
  ]
}

### helpers.threads.INFINITE_QUEUE_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.threads.Job

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doWork"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.threads.Job.doWork

- Kind: method
- Signature: (self, worker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.Job"
}

### helpers.threads.PriorityQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_get", 
    "_init", 
    "_put", 
    "_qsize"
  ], 
  "bases": [
    "Queue.Queue"
  ]
}

### helpers.threads.PriorityQueue._get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.PriorityQueue"
}

### helpers.threads.PriorityQueue._init

- Kind: method
- Signature: (self, maxsize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.PriorityQueue"
}

### helpers.threads.PriorityQueue._put

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.PriorityQueue"
}

### helpers.threads.PriorityQueue._qsize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.PriorityQueue"
}

### helpers.threads.QueueEmptyError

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

### helpers.threads.TerminateJob

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "doWork"
  ], 
  "bases": [
    "helpers.threads.Job"
  ]
}

### helpers.threads.TerminateJob.doWork

- Kind: method
- Signature: (self, worker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.TerminateJob"
}

### helpers.threads.ThreadPool

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_createNewWorker", 
    "isRunning", 
    "putJob", 
    "putLowPriorityJob", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.threads.ThreadPool._createNewWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.putJob

- Kind: method
- Signature: (self, job)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.putLowPriorityJob

- Kind: method
- Signature: (self, job)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.Worker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "run", 
    "terminate"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### helpers.threads.Worker.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.Worker"
}

### helpers.threads.Worker.terminate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.threads.Worker"
}

### helpers.threads._DEFAULT_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.threads._LOW_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.threads._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### helpers.threads.xrange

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

- helpers.threads.Job — DECLARES_METHOD → helpers.threads.Job.doWork (Runtime class dictionary)
- helpers.threads.Job — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.threads.PriorityQueue — DECLARES_METHOD → helpers.threads.PriorityQueue._get (Runtime class dictionary)
- helpers.threads.PriorityQueue — DECLARES_METHOD → helpers.threads.PriorityQueue._init (Runtime class dictionary)
- helpers.threads.PriorityQueue — DECLARES_METHOD → helpers.threads.PriorityQueue._put (Runtime class dictionary)
- helpers.threads.PriorityQueue — DECLARES_METHOD → helpers.threads.PriorityQueue._qsize (Runtime class dictionary)
- helpers.threads.PriorityQueue — INHERITS → Queue.Queue (Runtime class __bases__)
- helpers.threads.QueueEmptyError — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.threads.TerminateJob — DECLARES_METHOD → helpers.threads.TerminateJob.doWork (Runtime class dictionary)
- helpers.threads.TerminateJob — INHERITS → helpers.threads.Job (Runtime class __bases__)
- helpers.threads.ThreadPool — DECLARES_METHOD → helpers.threads.ThreadPool._createNewWorker (Runtime class dictionary)
- helpers.threads.ThreadPool — DECLARES_METHOD → helpers.threads.ThreadPool.putJob (Runtime class dictionary)
- helpers.threads.ThreadPool — DECLARES_METHOD → helpers.threads.ThreadPool.putLowPriorityJob (Runtime class dictionary)
- helpers.threads.ThreadPool — DECLARES_METHOD → helpers.threads.ThreadPool.start (Runtime class dictionary)
- helpers.threads.ThreadPool — DECLARES_METHOD → helpers.threads.ThreadPool.stop (Runtime class dictionary)
- helpers.threads.ThreadPool — DECLARES_PROPERTY → helpers.threads.ThreadPool.isRunning (Runtime property descriptor)
- helpers.threads.ThreadPool — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.threads.Worker — DECLARES_METHOD → helpers.threads.Worker.run (Runtime class dictionary)
- helpers.threads.Worker — DECLARES_METHOD → helpers.threads.Worker.terminate (Runtime class dictionary)
- helpers.threads.Worker — INHERITS → threading.Thread (Runtime class __bases__)
- helpers.threads.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.threads — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.threads — IMPORTS → logging (Runtime module namespace reference)
- helpers.threads — IMPORTS → threading (Runtime module namespace reference)
- helpers.threads — IMPORTS → time (Runtime module namespace reference)
- helpers.threads — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:23Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 26 relationships.
