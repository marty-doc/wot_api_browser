# frameworks.wulf.view.layout_manager runtime API

- Module: frameworks.wulf.view.layout_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:53Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### frameworks.wulf.view.layout_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LayoutManager", 
    "PyObjectEntity", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "logging", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### frameworks.wulf.view.layout_manager.LayoutManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "createAbsoluteLayout", 
    "destroy", 
    "destroyLayouts", 
    "getLayoutByName"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.view.layout_manager.LayoutManager.create

- Kind: method
- Signature: (cls, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager.LayoutManager.createAbsoluteLayout

- Kind: method
- Signature: (self, appNS, layoutName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "layoutName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager.LayoutManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager.LayoutManager.destroyLayouts

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager.LayoutManager.getLayoutByName

- Kind: method
- Signature: (self, appNS, layoutName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.LayoutManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "layoutName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/layout_manager.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager.PyObjectEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.view.layout_manager.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity"
}

### frameworks.wulf.view.layout_manager.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.layout_manager.PyObjectEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/py_object_binder.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.layout_manager._logger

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

### frameworks.wulf.view.layout_manager.defaultdict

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

### frameworks.wulf.view.layout_manager.viewitems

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

### frameworks.wulf.view.layout_manager.viewvalues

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

- frameworks.wulf.view.layout_manager.LayoutManager — DECLARES_METHOD → frameworks.wulf.view.layout_manager.LayoutManager.create (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.LayoutManager — DECLARES_METHOD → frameworks.wulf.view.layout_manager.LayoutManager.createAbsoluteLayout (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.LayoutManager — DECLARES_METHOD → frameworks.wulf.view.layout_manager.LayoutManager.destroy (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.LayoutManager — DECLARES_METHOD → frameworks.wulf.view.layout_manager.LayoutManager.destroyLayouts (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.LayoutManager — DECLARES_METHOD → frameworks.wulf.view.layout_manager.LayoutManager.getLayoutByName (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.LayoutManager — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.layout_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.layout_manager.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.layout_manager.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.layout_manager.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.layout_manager.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.layout_manager.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.view.layout_manager.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.view.layout_manager.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.view.layout_manager.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.layout_manager.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- frameworks.wulf.view.layout_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- frameworks.wulf.view.layout_manager — IMPORTS → logging (Runtime module namespace reference)
- frameworks.wulf.view.layout_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:53Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
