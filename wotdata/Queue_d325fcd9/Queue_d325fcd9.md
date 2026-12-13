# Queue runtime API

- Module: Queue
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:36:49Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### Queue

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Empty", 
    "Full", 
    "LifoQueue", 
    "PriorityQueue", 
    "Queue", 
    "_threading", 
    "_time", 
    "deque", 
    "heapq"
  ]
}

### Queue.Empty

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

### Queue.Full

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

### Queue.LifoQueue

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

### Queue.LifoQueue._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.LifoQueue"
}

### Queue.LifoQueue._init

- Kind: method
- Signature: (self, maxsize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.LifoQueue"
}

### Queue.LifoQueue._put

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.LifoQueue"
}

### Queue.LifoQueue._qsize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.LifoQueue"
}

### Queue.PriorityQueue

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

### Queue.PriorityQueue._get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.PriorityQueue"
}

### Queue.PriorityQueue._init

- Kind: method
- Signature: (self, maxsize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.PriorityQueue"
}

### Queue.PriorityQueue._put

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.PriorityQueue"
}

### Queue.PriorityQueue._qsize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.PriorityQueue"
}

### Queue.Queue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_get", 
    "_init", 
    "_put", 
    "_qsize", 
    "empty", 
    "full", 
    "get", 
    "get_nowait", 
    "join", 
    "put", 
    "put_nowait", 
    "qsize", 
    "task_done"
  ], 
  "bases": []
}

### Queue.Queue._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue._init

- Kind: method
- Signature: (self, maxsize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue._put

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue._qsize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue.empty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue.full

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue.get_nowait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue.join

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue.put

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue.put_nowait

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue.qsize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue.Queue.task_done

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Queue.Queue"
}

### Queue._time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true
}

### Queue.deque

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Queue.Empty — INHERITS → exceptions.Exception (Runtime class __bases__)
- Queue.Full — INHERITS → exceptions.Exception (Runtime class __bases__)
- Queue.LifoQueue — DECLARES_METHOD → Queue.LifoQueue._get (Runtime class dictionary)
- Queue.LifoQueue — DECLARES_METHOD → Queue.LifoQueue._init (Runtime class dictionary)
- Queue.LifoQueue — DECLARES_METHOD → Queue.LifoQueue._put (Runtime class dictionary)
- Queue.LifoQueue — DECLARES_METHOD → Queue.LifoQueue._qsize (Runtime class dictionary)
- Queue.LifoQueue — INHERITS → Queue.Queue (Runtime class __bases__)
- Queue.PriorityQueue — DECLARES_METHOD → Queue.PriorityQueue._get (Runtime class dictionary)
- Queue.PriorityQueue — DECLARES_METHOD → Queue.PriorityQueue._init (Runtime class dictionary)
- Queue.PriorityQueue — DECLARES_METHOD → Queue.PriorityQueue._put (Runtime class dictionary)
- Queue.PriorityQueue — DECLARES_METHOD → Queue.PriorityQueue._qsize (Runtime class dictionary)
- Queue.PriorityQueue — INHERITS → Queue.Queue (Runtime class __bases__)
- Queue.Queue — DECLARES_METHOD → Queue.Queue._get (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue._init (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue._put (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue._qsize (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue.empty (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue.full (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue.get (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue.get_nowait (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue.join (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue.put (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue.put_nowait (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue.qsize (Runtime class dictionary)
- Queue.Queue — DECLARES_METHOD → Queue.Queue.task_done (Runtime class dictionary)
- Queue.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- Queue — IMPORTS → heapq (Runtime module namespace reference)
- Queue — IMPORTS → threading (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:49Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.
