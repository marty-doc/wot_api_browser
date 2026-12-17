# frameworks.wulf.resource_manager runtime API

- Module: frameworks.wulf.resource_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:51Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### frameworks.wulf.resource_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "PyObjectEntity", 
    "ResourceManager", 
    "absolute_import", 
    "typing"
  ]
}

### frameworks.wulf.resource_manager.PyObjectEntity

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

### frameworks.wulf.resource_manager.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity", 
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

### frameworks.wulf.resource_manager.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity", 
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

### frameworks.wulf.resource_manager.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity", 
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

### frameworks.wulf.resource_manager.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity", 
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

### frameworks.wulf.resource_manager.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity"
}

### frameworks.wulf.resource_manager.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity", 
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

### frameworks.wulf.resource_manager.ResourceManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getImagePath", 
    "getRootNode", 
    "getSoundEffectId", 
    "getTranslatedText"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.resource_manager.ResourceManager.create

- Kind: method
- Signature: (cls, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.resource_manager.ResourceManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.resource_manager.ResourceManager.getImagePath

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.resource_manager.ResourceManager.getRootNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.resource_manager.ResourceManager.getSoundEffectId

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.resource_manager.ResourceManager.getTranslatedText

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/resource_manager.py", 
    "first_line": 29, 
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

- frameworks.wulf.resource_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.resource_manager.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.resource_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.resource_manager.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.resource_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.resource_manager.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.resource_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.resource_manager.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.resource_manager.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.resource_manager.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.resource_manager.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.resource_manager.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.resource_manager.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.resource_manager.ResourceManager — DECLARES_METHOD → frameworks.wulf.resource_manager.ResourceManager.create (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager — DECLARES_METHOD → frameworks.wulf.resource_manager.ResourceManager.destroy (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager — DECLARES_METHOD → frameworks.wulf.resource_manager.ResourceManager.getImagePath (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager — DECLARES_METHOD → frameworks.wulf.resource_manager.ResourceManager.getRootNode (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager — DECLARES_METHOD → frameworks.wulf.resource_manager.ResourceManager.getSoundEffectId (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager — DECLARES_METHOD → frameworks.wulf.resource_manager.ResourceManager.getTranslatedText (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.resource_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:51Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
