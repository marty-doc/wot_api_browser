# Listener runtime API

- Module: Listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:31Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### Listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FunctionListeners", 
    "Listenable", 
    "_ListenerDispatch", 
    "_ListenerFunc", 
    "_Listeners", 
    "absolute_import", 
    "copy", 
    "weakref"
  ]
}

### Listener.FunctionListeners

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "append", 
    "remove", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Listener.FunctionListeners.append

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener.FunctionListeners", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Listener.FunctionListeners.remove

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener.FunctionListeners", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Listener.FunctionListeners.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener.FunctionListeners", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Listener.Listenable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addListener", 
    "removeListener"
  ], 
  "bases": []
}

### Listener.Listenable.addListener

- Kind: method
- Signature: (self, eventName, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener.Listenable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Listener.Listenable.removeListener

- Kind: method
- Signature: (self, eventName, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener.Listenable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Listener._ListenerDispatch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### Listener._ListenerFunc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "alive", 
    "get", 
    "matches"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Listener._ListenerFunc.alive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener._ListenerFunc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Listener._ListenerFunc.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener._ListenerFunc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Listener._ListenerFunc.matches

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener._ListenerFunc", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Listener._Listeners

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addListener", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Listener._Listeners.addListener

- Kind: method
- Signature: (self, eventName, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener._Listeners", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Listener._Listeners.removeListener

- Kind: method
- Signature: (self, eventName, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Listener._Listeners", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Listener.py", 
    "first_line": 36, 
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

- Listener.FunctionListeners — DECLARES_METHOD → Listener.FunctionListeners.append (Runtime class dictionary)
- Listener.FunctionListeners — DECLARES_METHOD → Listener.FunctionListeners.remove (Runtime class dictionary)
- Listener.FunctionListeners — DECLARES_METHOD → Listener.FunctionListeners.reset (Runtime class dictionary)
- Listener.FunctionListeners — INHERITS → __builtin__.object (Runtime class __bases__)
- Listener.Listenable — DECLARES_METHOD → Listener.Listenable.addListener (Runtime class dictionary)
- Listener.Listenable — DECLARES_METHOD → Listener.Listenable.removeListener (Runtime class dictionary)
- Listener._ListenerFunc — DECLARES_METHOD → Listener._ListenerFunc.alive (Runtime class dictionary)
- Listener._ListenerFunc — DECLARES_METHOD → Listener._ListenerFunc.get (Runtime class dictionary)
- Listener._ListenerFunc — DECLARES_METHOD → Listener._ListenerFunc.matches (Runtime class dictionary)
- Listener._ListenerFunc — INHERITS → __builtin__.object (Runtime class __bases__)
- Listener._Listeners — DECLARES_METHOD → Listener._Listeners.addListener (Runtime class dictionary)
- Listener._Listeners — DECLARES_METHOD → Listener._Listeners.removeListener (Runtime class dictionary)
- Listener._Listeners — INHERITS → __builtin__.object (Runtime class __bases__)
- Listener — IMPORTS → copy (Runtime module namespace reference)
- Listener — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:31Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
