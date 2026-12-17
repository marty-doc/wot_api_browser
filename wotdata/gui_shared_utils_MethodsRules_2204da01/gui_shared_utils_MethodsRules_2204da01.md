# gui.shared.utils.MethodsRules runtime API

- Module: gui.shared.utils.MethodsRules
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:18Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.shared.utils.MethodsRules

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MethodType", 
    "MethodsRules", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "defaultdict", 
    "logging"
  ]
}

### gui.shared.utils.MethodsRules.MethodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instancemethod(function, instance, class)

Create an instance method object.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "im_class", 
    "im_func", 
    "im_self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.MethodsRules.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.MethodsRules.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.MethodsRules.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.utils.MethodsRules.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.MethodsRules.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.MethodsRules.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.MethodsRules.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.MethodsRules.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.MethodsRules._logger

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

### gui.shared.utils.MethodsRules.copy

- Kind: function
- Signature: (wrapper, wrapped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "wrapper", 
      "wrapped"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.MethodsRules.defaultdict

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.MethodsRules.MethodType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.MethodsRules.MethodsRules — DECLARES_METHOD → gui.shared.utils.MethodsRules.MethodsRules.clear (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules — DECLARES_METHOD → gui.shared.utils.MethodsRules.MethodsRules.delay (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules — DECLARES_METHOD → gui.shared.utils.MethodsRules.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules — DECLARES_METHOD → gui.shared.utils.MethodsRules.MethodsRules.isSkipable (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules — DECLARES_METHOD → gui.shared.utils.MethodsRules.MethodsRules.processDelayer (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules — DECLARES_METHOD → gui.shared.utils.MethodsRules.MethodsRules.skip (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules — DECLARES_METHOD → gui.shared.utils.MethodsRules.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.MethodsRules.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.MethodsRules — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.MethodsRules — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:18Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
