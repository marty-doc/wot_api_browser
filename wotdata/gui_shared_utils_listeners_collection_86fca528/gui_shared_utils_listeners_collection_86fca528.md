# gui.shared.utils.listeners_collection runtime API

- Module: gui.shared.utils.listeners_collection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:17Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.shared.utils.listeners_collection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IListenersCollection", 
    "ListenersCollection", 
    "_logger", 
    "absolute_import", 
    "itertools", 
    "logging"
  ]
}

### gui.shared.utils.listeners_collection.IListenersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addListener", 
    "addMutualListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.listeners_collection.IListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.IListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.IListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.IListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mutualListeners"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.IListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.IListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_invokeListeners", 
    "_setListenerClass", 
    "addListener", 
    "addMutualListeners", 
    "clear", 
    "getListenersIterator", 
    "hasListener", 
    "removeListener", 
    "resume", 
    "suspend"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

### gui.shared.utils.listeners_collection.ListenersCollection._invokeListeners

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection._setListenerClass

- Kind: method
- Signature: (self, listenerClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listenerClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mutualListeners"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection.hasListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection.ListenersCollection.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.listeners_collection.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.listeners_collection._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.listeners_collection.IListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.IListenersCollection.addListener (Runtime class dictionary)
- gui.shared.utils.listeners_collection.IListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.IListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.shared.utils.listeners_collection.IListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.IListenersCollection.removeListener (Runtime class dictionary)
- gui.shared.utils.listeners_collection.IListenersCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection.addListener (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection.clear (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection.hasListener (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection.removeListener (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection.resume (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — DECLARES_METHOD → gui.shared.utils.listeners_collection.ListenersCollection.suspend (Runtime class dictionary)
- gui.shared.utils.listeners_collection.ListenersCollection — INHERITS → gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.shared.utils.listeners_collection — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.listeners_collection — IMPORTS → itertools (Runtime module namespace reference)
- gui.shared.utils.listeners_collection — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:17Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 18 relationships.
