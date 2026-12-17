# helpers.aop runtime API

- Module: helpers.aop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:10Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### helpers.aop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Aspect", 
    "AspectType", 
    "CallData", 
    "DummyAspect", 
    "Pointcut", 
    "PointcutType", 
    "Weaver", 
    "_addPointcutableTag", 
    "_hasWrappedMethod", 
    "_isearch", 
    "_logger", 
    "_pointcutableCriteria", 
    "_regexpCriteria", 
    "_restore", 
    "absolute_import", 
    "copy", 
    "execFunction", 
    "logging", 
    "partial", 
    "pointcutable", 
    "raise_", 
    "re", 
    "sys", 
    "traceback", 
    "types", 
    "weakref", 
    "wrap"
  ]
}

### helpers.aop.Aspect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "atCall", 
    "atRaise", 
    "atReturn", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.Aspect.atCall

- Kind: method
- Signature: (self, cd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Aspect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.Aspect.atRaise

- Kind: method
- Signature: (self, cd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Aspect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.Aspect.atReturn

- Kind: method
- Signature: (self, cd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Aspect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.Aspect.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Aspect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.AspectType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.CallData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_packArgs", 
    "args", 
    "avoid", 
    "change", 
    "changeArgs", 
    "cls", 
    "exception", 
    "exceptionIs", 
    "findArg", 
    "function", 
    "kwargs", 
    "returned", 
    "self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.CallData._packArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.CallData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.CallData.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

### helpers.aop.CallData.avoid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.CallData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.CallData.change

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.CallData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.CallData.changeArgs

- Kind: method
- Signature: (self, *changes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.CallData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.aop.CallData.cls

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

### helpers.aop.CallData.exception

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

### helpers.aop.CallData.exceptionIs

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.CallData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.CallData.findArg

- Kind: method
- Signature: (self, argIndex, argName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.CallData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "argIndex", 
      "argName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.CallData.function

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

### helpers.aop.CallData.kwargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

### helpers.aop.CallData.returned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

### helpers.aop.CallData.self

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.aop.CallData"
}

### helpers.aop.DummyAspect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "atCall"
  ], 
  "bases": [
    "helpers.aop.Aspect"
  ]
}

### helpers.aop.DummyAspect.atCall

- Kind: method
- Signature: (self, cd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.DummyAspect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.Pointcut

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addAspect", 
    "clear", 
    "getNs"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### helpers.aop.Pointcut.addAspect

- Kind: method
- Signature: (self, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Pointcut", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.aop.Pointcut.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Pointcut", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.Pointcut.getNs

- Kind: method
- Signature: (self, path, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Pointcut", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.PointcutType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.Weaver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Weaver__pointcuts", 
    "addAspect", 
    "avoid", 
    "clear", 
    "findPointcut", 
    "weave"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.Weaver.addAspect

- Kind: method
- Signature: (self, idx, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Weaver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "aspect"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.aop.Weaver.avoid

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Weaver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.Weaver.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Weaver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.Weaver.findPointcut

- Kind: method
- Signature: (self, pointcut)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Weaver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointcut"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.Weaver.weave

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.aop.Weaver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.aop._addPointcutableTag

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop._hasWrappedMethod

- Kind: function
- Signature: (clazz, function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clazz", 
      "function"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop._isearch

- Kind: function
- Signature: (ns, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ns", 
      "criteria"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop._logger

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

### helpers.aop._pointcutableCriteria

- Kind: function
- Signature: (func, pointcutTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "pointcutTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop._regexpCriteria

- Kind: function
- Signature: (func, regexp, match)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "regexp", 
      "match"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop._restore

- Kind: function
- Signature: (ns, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ns", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.copy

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

### helpers.aop.execFunction

- Kind: function
- Signature: (wrapped, args, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "args", 
      "kwargs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.aop.pointcutable

- Kind: function
- Signature: (pointcutTag=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pointcutTag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.raise_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tp", 
      "value", 
      "tb"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "<string>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.aop.wrap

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
    "filename": "scripts/client/helpers/aop.py", 
    "first_line": 108, 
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

- helpers.aop.AspectType — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.aop.Aspect — DECLARES_METHOD → helpers.aop.Aspect.atCall (Runtime class dictionary)
- helpers.aop.Aspect — DECLARES_METHOD → helpers.aop.Aspect.atRaise (Runtime class dictionary)
- helpers.aop.Aspect — DECLARES_METHOD → helpers.aop.Aspect.atReturn (Runtime class dictionary)
- helpers.aop.Aspect — DECLARES_METHOD → helpers.aop.Aspect.clear (Runtime class dictionary)
- helpers.aop.Aspect — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.aop.CallData — DECLARES_METHOD → helpers.aop.CallData._packArgs (Runtime class dictionary)
- helpers.aop.CallData — DECLARES_METHOD → helpers.aop.CallData.avoid (Runtime class dictionary)
- helpers.aop.CallData — DECLARES_METHOD → helpers.aop.CallData.change (Runtime class dictionary)
- helpers.aop.CallData — DECLARES_METHOD → helpers.aop.CallData.changeArgs (Runtime class dictionary)
- helpers.aop.CallData — DECLARES_METHOD → helpers.aop.CallData.exceptionIs (Runtime class dictionary)
- helpers.aop.CallData — DECLARES_METHOD → helpers.aop.CallData.findArg (Runtime class dictionary)
- helpers.aop.CallData — DECLARES_PROPERTY → helpers.aop.CallData.args (Runtime property descriptor)
- helpers.aop.CallData — DECLARES_PROPERTY → helpers.aop.CallData.cls (Runtime property descriptor)
- helpers.aop.CallData — DECLARES_PROPERTY → helpers.aop.CallData.exception (Runtime property descriptor)
- helpers.aop.CallData — DECLARES_PROPERTY → helpers.aop.CallData.function (Runtime property descriptor)
- helpers.aop.CallData — DECLARES_PROPERTY → helpers.aop.CallData.kwargs (Runtime property descriptor)
- helpers.aop.CallData — DECLARES_PROPERTY → helpers.aop.CallData.returned (Runtime property descriptor)
- helpers.aop.CallData — DECLARES_PROPERTY → helpers.aop.CallData.self (Runtime property descriptor)
- helpers.aop.CallData — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.aop.DummyAspect — DECLARES_METHOD → helpers.aop.DummyAspect.atCall (Runtime class dictionary)
- helpers.aop.DummyAspect — INHERITS → helpers.aop.Aspect (Runtime class __bases__)
- helpers.aop.PointcutType — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.aop.Pointcut — DECLARES_METHOD → helpers.aop.Pointcut.addAspect (Runtime class dictionary)
- helpers.aop.Pointcut — DECLARES_METHOD → helpers.aop.Pointcut.clear (Runtime class dictionary)
- helpers.aop.Pointcut — DECLARES_METHOD → helpers.aop.Pointcut.getNs (Runtime class dictionary)
- helpers.aop.Pointcut — INHERITS → __builtin__.list (Runtime class __bases__)
- helpers.aop.Weaver — DECLARES_METHOD → helpers.aop.Weaver.addAspect (Runtime class dictionary)
- helpers.aop.Weaver — DECLARES_METHOD → helpers.aop.Weaver.avoid (Runtime class dictionary)
- helpers.aop.Weaver — DECLARES_METHOD → helpers.aop.Weaver.clear (Runtime class dictionary)
- helpers.aop.Weaver — DECLARES_METHOD → helpers.aop.Weaver.findPointcut (Runtime class dictionary)
- helpers.aop.Weaver — DECLARES_METHOD → helpers.aop.Weaver.weave (Runtime class dictionary)
- helpers.aop.Weaver — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.aop.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.aop — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.aop — IMPORTS → logging (Runtime module namespace reference)
- helpers.aop — IMPORTS → re (Runtime module namespace reference)
- helpers.aop — IMPORTS → sys (Runtime module namespace reference)
- helpers.aop — IMPORTS → traceback (Runtime module namespace reference)
- helpers.aop — IMPORTS → types (Runtime module namespace reference)
- helpers.aop — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:10Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 41 relationships.
