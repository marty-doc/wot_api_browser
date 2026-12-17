# helpers.dependency runtime API

- Module: helpers.dependency
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:19Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### helpers.dependency

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "DependencyError", 
    "DependencyManager", 
    "InterfaceType", 
    "SequenceIDGenerator", 
    "SoftException", 
    "_DependencyItem", 
    "_MAX_ORDER_NUMBER", 
    "_RuntimeItem", 
    "_ServiceDescriptor", 
    "_g_manager", 
    "_logger", 
    "_orderGen", 
    "absolute_import", 
    "basestring", 
    "clear", 
    "configure", 
    "descriptor", 
    "functools", 
    "getargspec", 
    "inspect", 
    "instance", 
    "isConfigured", 
    "logging", 
    "replaceInstance", 
    "replace_none_kwargs", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### helpers.dependency.DependencyError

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

### helpers.dependency.DependencyManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_DependencyManager__replacedServices", 
    "_DependencyManager__services", 
    "_validate", 
    "addConfig", 
    "addInstance", 
    "addRuntime", 
    "clear", 
    "getService", 
    "replaceInstance"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency.DependencyManager._validate

- Kind: method
- Signature: (self, class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.DependencyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "class_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.DependencyManager.addConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.DependencyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.DependencyManager.addInstance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.DependencyManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "class_", 
      "obj", 
      "finalizer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.DependencyManager.addRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.DependencyManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "class_", 
      "creator", 
      "finalizer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.DependencyManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.DependencyManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.DependencyManager.getService

- Kind: method
- Signature: (self, class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.DependencyManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "class_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.DependencyManager.replaceInstance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.DependencyManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "class_", 
      "obj", 
      "finalizer", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.dependency.SequenceIDGenerator"
}

### helpers.dependency.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.dependency.SequenceIDGenerator"
}

### helpers.dependency.SoftException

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

### helpers.dependency._DependencyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_finalizer", 
    "_order", 
    "_service", 
    "clear", 
    "finalize", 
    "order", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency._DependencyItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency._DependencyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency._DependencyItem.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency._DependencyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency._DependencyItem.order

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency._DependencyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency._DependencyItem.value

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency._DependencyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency._MAX_ORDER_NUMBER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.dependency._RuntimeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RuntimeItem__creator", 
    "_RuntimeItem__isCreatorInvoked", 
    "clear", 
    "value"
  ], 
  "bases": [
    "helpers.dependency._DependencyItem"
  ]
}

### helpers.dependency._RuntimeItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency._RuntimeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency._RuntimeItem.value

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.dependency._RuntimeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency._ServiceDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_ServiceDescriptor__class"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency._logger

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

### helpers.dependency._orderGen

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

### helpers.dependency.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency.clear

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.configure

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.descriptor

- Kind: function
- Signature: (class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "class_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.getargspec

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/backport/inspect.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.instance

- Kind: function
- Signature: (class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "class_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.isConfigured

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.replaceInstance

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "class_", 
      "obj", 
      "finalizer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.dependency.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### helpers.dependency.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.dependency.DependencyError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- helpers.dependency.DependencyManager — DECLARES_METHOD → helpers.dependency.DependencyManager._validate (Runtime class dictionary)
- helpers.dependency.DependencyManager — DECLARES_METHOD → helpers.dependency.DependencyManager.addConfig (Runtime class dictionary)
- helpers.dependency.DependencyManager — DECLARES_METHOD → helpers.dependency.DependencyManager.addInstance (Runtime class dictionary)
- helpers.dependency.DependencyManager — DECLARES_METHOD → helpers.dependency.DependencyManager.addRuntime (Runtime class dictionary)
- helpers.dependency.DependencyManager — DECLARES_METHOD → helpers.dependency.DependencyManager.clear (Runtime class dictionary)
- helpers.dependency.DependencyManager — DECLARES_METHOD → helpers.dependency.DependencyManager.getService (Runtime class dictionary)
- helpers.dependency.DependencyManager — DECLARES_METHOD → helpers.dependency.DependencyManager.replaceInstance (Runtime class dictionary)
- helpers.dependency.DependencyManager — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.dependency.SequenceIDGenerator — DECLARES_METHOD → helpers.dependency.SequenceIDGenerator.clear (Runtime class dictionary)
- helpers.dependency.SequenceIDGenerator — DECLARES_METHOD → helpers.dependency.SequenceIDGenerator.max (Runtime class dictionary)
- helpers.dependency.SequenceIDGenerator — DECLARES_METHOD → helpers.dependency.SequenceIDGenerator.next (Runtime class dictionary)
- helpers.dependency.SequenceIDGenerator — DECLARES_PROPERTY → helpers.dependency.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- helpers.dependency.SequenceIDGenerator — DECLARES_PROPERTY → helpers.dependency.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- helpers.dependency.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.dependency.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.dependency._DependencyItem — DECLARES_METHOD → helpers.dependency._DependencyItem.clear (Runtime class dictionary)
- helpers.dependency._DependencyItem — DECLARES_METHOD → helpers.dependency._DependencyItem.finalize (Runtime class dictionary)
- helpers.dependency._DependencyItem — DECLARES_METHOD → helpers.dependency._DependencyItem.order (Runtime class dictionary)
- helpers.dependency._DependencyItem — DECLARES_METHOD → helpers.dependency._DependencyItem.value (Runtime class dictionary)
- helpers.dependency._DependencyItem — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.dependency._RuntimeItem — DECLARES_METHOD → helpers.dependency._RuntimeItem.clear (Runtime class dictionary)
- helpers.dependency._RuntimeItem — DECLARES_METHOD → helpers.dependency._RuntimeItem.value (Runtime class dictionary)
- helpers.dependency._RuntimeItem — INHERITS → helpers.dependency._DependencyItem (Runtime class __bases__)
- helpers.dependency._ServiceDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.dependency.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.dependency.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.dependency — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.dependency — EXPOSES_RUNTIME_INSTANCE → ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- helpers.dependency — IMPORTS → functools (Runtime module namespace reference)
- helpers.dependency — IMPORTS → inspect (Runtime module namespace reference)
- helpers.dependency — IMPORTS → logging (Runtime module namespace reference)
- helpers.dependency — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:19Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 33 relationships.
