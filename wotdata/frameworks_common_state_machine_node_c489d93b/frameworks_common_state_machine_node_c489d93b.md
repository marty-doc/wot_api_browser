# frameworks_common.state_machine.node runtime API

- Module: frameworks_common.state_machine.node
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:57Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### frameworks_common.state_machine.node

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Node", 
    "NodeError", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "weakref"
  ]
}

### frameworks_common.state_machine.node.Node

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Node__children", 
    "_Node__counter", 
    "_Node__genID", 
    "_Node__id", 
    "_Node__parent", 
    "_addChild", 
    "_removeChild", 
    "addChild", 
    "clear", 
    "getChildByIndex", 
    "getChildren", 
    "getNodeID", 
    "getParent", 
    "removeChild", 
    "visitInOrder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.node.Node._Node__genID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node._addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node._removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node.getChildByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node.getChildren

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filter_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node.getNodeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node.getParent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.Node.visitInOrder

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.node.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filter_"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.node.NodeError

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

### frameworks_common.state_machine.node.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks_common.state_machine.node.NodeError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node._Node__genID (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node._addChild (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node._removeChild (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node.addChild (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node.clear (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node.getChildByIndex (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node.getChildren (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node.getNodeID (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node.getParent (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — DECLARES_METHOD → frameworks_common.state_machine.node.Node.visitInOrder (Runtime class dictionary)
- frameworks_common.state_machine.node.Node — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.node — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:57Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
