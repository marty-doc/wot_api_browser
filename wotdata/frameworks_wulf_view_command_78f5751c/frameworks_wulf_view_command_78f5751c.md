# frameworks.wulf.view.command runtime API

- Module: frameworks.wulf.view.command
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:53Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### frameworks.wulf.view.command

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Command", 
    "Event", 
    "PyObjectCommand", 
    "PyObjectEntity", 
    "absolute_import", 
    "typing"
  ]
}

### frameworks.wulf.view.command.Command

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Command__event", 
    "_cNotify", 
    "_unbind", 
    "execute", 
    "name"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.view.command.Command._cNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.Command", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/command.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.command.Command._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.Command", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/command.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.command.Command.execute

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.Command", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/command.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.command.Command.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.command.Command"
}

### frameworks.wulf.view.command.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### frameworks.wulf.view.command.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.view.command.PyObjectCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "execute", 
    "name"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

### frameworks.wulf.view.command.PyObjectCommand.execute

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

execute(self: _wulf.PyObjectCommand, args: BW::ScriptDict = {}) -> None


Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.PyObjectCommand", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "execute(self: _wulf.PyObjectCommand, args: BW::ScriptDict = {}) -> None\n", 
    "kind": "native_callable"
  }
}

### frameworks.wulf.view.command.PyObjectCommand.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.command.PyObjectCommand"
}

### frameworks.wulf.view.command.PyObjectEntity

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

### frameworks.wulf.view.command.PyObjectEntity._bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity", 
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

### frameworks.wulf.view.command.PyObjectEntity._unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity", 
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

### frameworks.wulf.view.command.PyObjectEntity.bind

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity", 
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

### frameworks.wulf.view.command.PyObjectEntity.isBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity", 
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

### frameworks.wulf.view.command.PyObjectEntity.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity"
}

### frameworks.wulf.view.command.PyObjectEntity.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks.wulf.view.command.Command — DECLARES_METHOD → frameworks.wulf.view.command.Command._cNotify (Runtime class dictionary)
- frameworks.wulf.view.command.Command — DECLARES_METHOD → frameworks.wulf.view.command.Command._unbind (Runtime class dictionary)
- frameworks.wulf.view.command.Command — DECLARES_METHOD → frameworks.wulf.view.command.Command.execute (Runtime class dictionary)
- frameworks.wulf.view.command.Command — DECLARES_PROPERTY → frameworks.wulf.view.command.Command.name (Runtime property descriptor)
- frameworks.wulf.view.command.Command — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.command.Event — DECLARES_METHOD → frameworks.wulf.view.command.Event.clear (Runtime class dictionary)
- frameworks.wulf.view.command.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- frameworks.wulf.view.command.PyObjectCommand — DECLARES_METHOD → frameworks.wulf.view.command.PyObjectCommand.execute (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectCommand — DECLARES_PROPERTY → frameworks.wulf.view.command.PyObjectCommand.name (Runtime property descriptor)
- frameworks.wulf.view.command.PyObjectCommand — INHERITS → _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.command.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.command.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.command.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.command.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.command.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectEntity — DECLARES_METHOD → frameworks.wulf.view.command.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectEntity — DECLARES_PROPERTY → frameworks.wulf.view.command.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.view.command.PyObjectEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.command — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:53Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
