# future.moves.queue runtime API

- Module: future.moves.queue
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:34Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### future.moves.queue

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Empty", 
    "Full", 
    "LifoQueue", 
    "PY3", 
    "PriorityQueue", 
    "Queue", 
    "absolute_import"
  ]
}

### future.moves.queue.Empty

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

### future.moves.queue.Full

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

### future.moves.queue.LifoQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### future.moves.queue.LifoQueue._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.LifoQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.LifoQueue._init

- Kind: method
- Signature: (self, maxsize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.LifoQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "maxsize"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.LifoQueue._put

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.LifoQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.LifoQueue._qsize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.LifoQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.moves.queue.PriorityQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### future.moves.queue.PriorityQueue._get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.PriorityQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "heappop"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.PriorityQueue._init

- Kind: method
- Signature: (self, maxsize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.PriorityQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "maxsize"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.PriorityQueue._put

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.PriorityQueue", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "heappush"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.PriorityQueue._qsize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.PriorityQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### future.moves.queue.Queue._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue._init

- Kind: method
- Signature: (self, maxsize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "maxsize"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue._put

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue._qsize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue.empty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue.full

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "block", 
      "timeout"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue.get_nowait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue.join

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue.put

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "block", 
      "timeout"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue.put_nowait

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue.qsize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.queue.Queue.task_done

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.queue.Queue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/Queue.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.moves.queue.Empty — INHERITS → exceptions.Exception (Runtime class __bases__)
- future.moves.queue.Full — INHERITS → exceptions.Exception (Runtime class __bases__)
- future.moves.queue.LifoQueue — DECLARES_METHOD → future.moves.queue.LifoQueue._get (Runtime class dictionary)
- future.moves.queue.LifoQueue — DECLARES_METHOD → future.moves.queue.LifoQueue._init (Runtime class dictionary)
- future.moves.queue.LifoQueue — DECLARES_METHOD → future.moves.queue.LifoQueue._put (Runtime class dictionary)
- future.moves.queue.LifoQueue — DECLARES_METHOD → future.moves.queue.LifoQueue._qsize (Runtime class dictionary)
- future.moves.queue.LifoQueue — INHERITS → Queue.Queue (Runtime class __bases__)
- future.moves.queue.PriorityQueue — DECLARES_METHOD → future.moves.queue.PriorityQueue._get (Runtime class dictionary)
- future.moves.queue.PriorityQueue — DECLARES_METHOD → future.moves.queue.PriorityQueue._init (Runtime class dictionary)
- future.moves.queue.PriorityQueue — DECLARES_METHOD → future.moves.queue.PriorityQueue._put (Runtime class dictionary)
- future.moves.queue.PriorityQueue — DECLARES_METHOD → future.moves.queue.PriorityQueue._qsize (Runtime class dictionary)
- future.moves.queue.PriorityQueue — INHERITS → Queue.Queue (Runtime class __bases__)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue._get (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue._init (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue._put (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue._qsize (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue.empty (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue.full (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue.get (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue.get_nowait (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue.join (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue.put (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue.put_nowait (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue.qsize (Runtime class dictionary)
- future.moves.queue.Queue — DECLARES_METHOD → future.moves.queue.Queue.task_done (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:34Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 25 relationships.
